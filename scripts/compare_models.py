"""두 모델에 같은 이력서를 여러 번 넣어 역량 추출을 채점하고 이긴 쪽을 고른다.

실행: python scripts/compare_models.py          (server/.env의 키를 쓴다. 이력서 3개 × 모델 2개 × 3번 = 18번 호출)
      python scripts/compare_models.py --rule   (AI 없이 사전 방식만 채점)

채점은 서버와 같은 길(by_ai → check)을 지난 결과로 한다. 정답표와 고르는 순서는 data/.../model_eval/answers.json.
"""
import json
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from dotenv import load_dotenv  # noqa: E402

load_dotenv(ROOT / "server" / ".env")

from server import cv, extract  # noqa: E402
from server.data import DIR, squeeze  # noqa: E402

TIMES = 3
OUT = ROOT / "docs" / "모델비교_결과.json"
ITEMS = json.loads((DIR / "model_eval" / "answers.json").read_text(encoding="utf-8"))["문항"]


def same(quote, accepted):
    q = squeeze(quote)
    return any(q in squeeze(a) or squeeze(a) in q for a in accepted)


def run(who, item):
    """이력서 하나를 한 번 읽혀 채점한다."""
    lines, job = cv.read(item["cv"], (DIR / item["cv"]).read_bytes()), item["직무"]
    start = time.perf_counter()
    try:
        reading = extract.by_rule(lines, job) if who == "사전 방식" else extract.by_ai(lines, job, who)
    except Exception as e:
        return {"cv": item["cv"], "error": type(e).__name__, "seconds": time.perf_counter() - start}
    seconds = time.perf_counter() - start
    locate = extract.Locator(lines)
    got = {s["name"]: [e["quote"] for e in s["evidence"]] for s in extract.check(lines, job, reading)["skills"]}
    answers = item["정답"]
    return {
        "cv": item["cv"], "seconds": seconds,
        "invented": [k for k, a in answers.items() if a is None and k in got],
        "missed": [k for k, a in answers.items() if a and not any(same(q, a) for q in got.get(k, []))],
        "hit": sum(bool(a) and any(same(q, a) for q in got.get(k, [])) for k, a in answers.items()),
        "quotes": len(reading["found"]), "quotes_ok": sum(bool(locate.find(f["quote"])) for f in reading["found"]),
    }


def total(who, runs):
    ok = [r for r in runs if "error" not in r]
    quotes = sum(r["quotes"] for r in ok)
    return {
        "모델": who, "실패한 호출": len(runs) - len(ok),
        "지어낸 역량": sum(len(r["invented"]) for r in ok), "맞힌 역량": sum(r["hit"] for r in ok),
        "맞힐 수 있던 역량": sum(sum(bool(a) for a in i["정답"].values()) for i in ITEMS) * (len(runs) // len(ITEMS)),
        "인용 원문 일치율": round(sum(r["quotes_ok"] for r in ok) / quotes, 3) if quotes else 0,
        "평균 초": round(sum(r["seconds"] for r in ok) / len(ok), 2) if ok else None,
        "지어낸 목록": sorted({f"{Path(r['cv']).stem}: {k}" for r in ok for k in r["invented"]}),
        "놓친 목록": sorted({f"{Path(r['cv']).stem}: {k}" for r in ok for k in r["missed"]}),
        "오류": sorted({r["error"] for r in runs if "error" in r}),
    }


def main():
    rows = [total("사전 방식", [run("사전 방식", i) for i in ITEMS])]
    if "--rule" not in sys.argv:
        if not extract.ai_ready():
            sys.exit("server/.env에 ANTHROPIC_API_KEY가 없습니다.")
        for model in extract.MODELS:
            with ThreadPoolExecutor(3) as pool:
                rows.append(total(model, list(pool.map(lambda i: run(model, i), ITEMS * TIMES))))
    for r in rows:
        print(json.dumps(r, ensure_ascii=False, indent=1))
    models = [r for r in rows[1:] if r["평균 초"] is not None]
    if not models:
        return
    best = min(models, key=lambda r: (r["실패한 호출"], r["지어낸 역량"], -r["맞힌 역량"], -r["인용 원문 일치율"], r["평균 초"]))
    OUT.write_text(json.dumps({"고른 모델": best["모델"], "이력서": len(ITEMS), "반복": TIMES, "결과": rows}, ensure_ascii=False, indent=1), encoding="utf-8")
    print("고른 모델:", best["모델"])


if __name__ == "__main__":
    main()
