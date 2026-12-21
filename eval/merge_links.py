"""두 모델이 고른 회사별 직무를 업종 규칙과 합쳐 server가 읽을 표를 만든다.

- 업종 규칙으로 들어 있던 회사는 두 모델이 모두 아니라고 할 때만 뺀다.
- 새로 넣는 회사는 한 모델이라도 '중심'이라고 했거나 두 모델이 모두 고른 곳만이다.
실행: python eval/merge_links.py → data/daejeon_jobs_20261221/job_links.json
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))

from server.data import CATEGORY, COMPANIES, DIR, JOBS  # noqa: E402

A, B = (json.loads((HERE / f"links_claude-{m}-5-5.json").read_text(encoding="utf-8")) for m in ("opus", "sonnet"))


def by_industry(c, job):
    return any(k in c["industry"] for k in job["관련업종키워드"]) or c["category"] in job["관련업종대분류"] or (job["id"] == "research_admin" and c["public"])


def fits(c, jid):
    a, b = A[f"{c['plain']}|{c['industry']}"], B[f"{c['plain']}|{c['industry']}"]
    one, two = (jid in x["core"] + x["some"] for x in (a, b))
    return (one or two) and by_industry(c, JOBS[jid]) or (one and two) or jid in a["core"] + b["core"]


if __name__ == "__main__":
    out = {f"{c['plain']}|{c['industry']}": [j for j in JOBS if (by_industry(c, JOBS[j]) if j == "business_support" else fits(c, j))] for c in COMPANIES}
    (DIR / "job_links.json").write_text("{\n" + ",\n".join(f"{json.dumps(k, ensure_ascii=False)}: {json.dumps(v)}" for k, v in sorted(out.items())) + "\n}\n", encoding="utf-8")
    bio = [c for c in COMPANIES if any(w in c["name"] for w in ("바이오", "제약", "테라퓨", "파마", "생명과학", "생명공학")) and "도매" not in c["industry"]]
    show = lambda f: f"{sum(f(c) for c in bio)}/{len(bio)}"
    print("이름이 바이오·제약인 회사가 바이오 직무에 든 수: 업종 규칙", show(lambda c: by_industry(c, JOBS["bio_pharma_research"])), "→ 합친 표", show(lambda c: "bio_pharma_research" in out[f"{c['plain']}|{c['industry']}"]))
    for j in JOBS:
        old, new = {c["id"] for c in COMPANIES if by_industry(c, JOBS[j])}, {c["id"] for c in COMPANIES if j in out[f"{c['plain']}|{c['industry']}"]}
        print(j, len(old), "→", len(new), "뺌", len(old - new), "더함", len(new - old))
