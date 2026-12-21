"""가상 이력서로 역량 추출과 회사 칸을 채점한다. 서버와 같은 길(cv.read → by_ai → check → match)을 지난다.

실행: python eval/score_cvs.py 개발|최종 [모델 ...] [--pdf]     모델 자리에 rule을 쓰면 사전 방식
"""
import json
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))

from dotenv import load_dotenv  # noqa: E402

load_dotenv(HERE.parent / "server" / ".env")

from server import cv, extract, match  # noqa: E402
from server.data import CERTS, POOL  # noqa: E402

PART = sys.argv[1] if __name__ == "__main__" else "개발"
CVS = json.loads((HERE / f"cvs_{PART}.json").read_text(encoding="utf-8"))
FIX = json.loads((HERE / "fixes.json").read_text(encoding="utf-8"))["고침"] if (HERE / "fixes.json").exists() else {}
YES = {"직접", "뜻만"}


def pdf(text):
    """같은 글을 PDF로 만들어 실제 올리기와 같은 조건으로 읽는다."""
    import pymupdf
    html = "".join(f"<h2>{t[3:]}</h2>" if t.startswith("## ") else f"<h3>{t[4:]}</h3>" if t.startswith("### ") else f"<p>• {t[2:]}</p>" if t else "" for t in text.splitlines())
    story, out = pymupdf.Story(html, user_css="body{font-size:10pt}"), HERE / "build"
    out.mkdir(exist_ok=True)
    path = out / f"{abs(hash(text))}.pdf"
    w, box, more = pymupdf.DocumentWriter(str(path)), pymupdf.paper_rect("a4"), 1
    while more:
        dev = w.begin_page(box)
        more, _ = story.place(box + (50, 50, -50, -50))
        story.draw(dev)
        w.end_page()
    w.close()
    return "cv.pdf", path.read_bytes()


def ask(lines, job, who):
    """동시 호출 한도에 걸리면 잠깐 쉬고 다시 묻는다. 채점이 한도 때문에 깨지지 않게 한다."""
    for wait in (2, 4, 8, 16, 0):
        try:
            return extract.by_ai(lines, job, who)
        except Exception as e:
            if "429" not in str(e) or not wait:
                raise
            time.sleep(wait)


def one(who, c, as_pdf):
    lines = cv.read(*(pdf(c["text"]) if as_pdf else ("cv.md", c["text"].encode())))
    start = time.perf_counter()
    reading = extract.by_rule(lines, c["job"]) if who == "rule" else ask(lines, c["job"], who)
    seconds = time.perf_counter() - start
    r = extract.check(lines, c["job"], reading)
    got, rows = {s["name"]: s["evidence"][0]["quote"] for s in r["skills"]}, []
    for name, state in c["answers"].items():
        want = FIX.get(f"{c['id']}/{name}", state in YES)
        if want is not None and want != (name in got):  # None은 사람마다 판단이 갈려 채점에서 뺀 문항
            rows.append({"cv": c["id"], "skill": name, "state": state, "error": "놓침" if want else "잘못 찾음", "line": c["lines"].get(name, ""), "quote": got.get(name, "")})
    e = r["experience"]
    truth = [n for n, s in c["answers"].items() if FIX.get(f"{c['id']}/{n}", s in YES)]
    a, b = match.score(c["job"], truth, {**c["experience"], "certs": [n for n in truth if n in CERTS]}), match.score(c["job"], list(got), {**e, "certs": [n for n in got if n in CERTS]})
    gaps = [abs(match.cells(a["total"], line, a["gate"]) - match.cells(b["total"], line, b["gate"])) for line in (match.cut(c["job"], x)[0] for x in POOL[c["job"]])]
    return {"cells": sum(g == 0 for g in gaps) / len(gaps), "near": sum(g <= 1 for g in gaps) / len(gaps), "far": max(gaps), "rows": rows, "seconds": seconds, "dropped": len(r["dropped"]), "exp": {k: e[k] == c["experience"][k] for k in ("projects", "interns", "awards")}}


def main(who, as_pdf=False):
    with ThreadPoolExecutor(6) as pool:
        out = list(pool.map(lambda c: one(who, c, as_pdf), CVS))
    judged = [(c["id"], n, s, FIX.get(f"{c['id']}/{n}", s in YES)) for c in CVS for n, s in c["answers"].items()]
    judged = [x for x in judged if x[3] is not None]
    rows = [r for o in out for r in o["rows"]]
    miss, wrong = [r for r in rows if r["error"] == "놓침"], [r for r in rows if r["error"] == "잘못 찾음"]
    yes = sum(x[3] for x in judged)
    hit = yes - len(miss)
    p, rc = hit / (hit + len(wrong)), hit / yes
    n = {s: sum(x[2] == s for x in judged) for s in ("직접", "뜻만", "함정", "없음")}
    return {"방식": who + (" · PDF" if as_pdf else ""), "문항": len(judged), "맞은 비율": round(1 - len(rows) / len(judged), 3), "정밀도": round(p, 3), "재현율": round(rc, 3), "F1": round(2 * p * rc / (p + rc), 3),
            "상태별 틀림": {s: f"{sum(r['state'] == s for r in rows)}/{n[s]}" for s in n}, "버린 인용": sum(o["dropped"] for o in out),
            "경험 수 맞음": {k: f"{sum(o['exp'][k] for o in out)}/{len(out)}" for k in ("projects", "interns", "awards")},
            "칸이 정답과 같은 회사": round(sum(o["cells"] for o in out) / len(out), 3), "한 칸 안쪽": round(sum(o["near"] for o in out) / len(out), 3), "칸이 가장 많이 어긋난 폭": max(o["far"] for o in out),
            "평균 초": round(sum(o["seconds"] for o in out) / len(out), 2), "틀린 문항": rows}


if __name__ == "__main__":
    names, as_pdf = [a for a in sys.argv[2:] if a != "--pdf"] or ["rule", "claude-sonnet-5-5"], "--pdf" in sys.argv
    for who in names:
        r = main(who, as_pdf)
        rows = r.pop("틀린 문항")
        print(json.dumps(r, ensure_ascii=False))
        for x in rows if who != "rule" else []:
            print("  ", x["error"], x["cv"], x["skill"], f"[{x['state']}]", "| 정답 줄:", x["line"], "| 찾은 근거:", x["quote"])
