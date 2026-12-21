"""서버의 직무 찾기를 채점한다. 첫 결과가 맞는 비율과, 여덟 직무에 없는 말을 걸러 내는 비율.

실행: python rag/score_jobs.py 개발|최종 [--rule]     --rule은 AI 없이 검색만
"""
import json
import os
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))

from dotenv import load_dotenv  # noqa: E402

load_dotenv(HERE.parent / "server" / ".env")
os.environ["AI_CALLS_PER_HOUR"] = "100000"
if "--rule" in sys.argv:
    os.environ["ANTHROPIC_API_KEY"] = ""

from server import search  # noqa: E402

PART = sys.argv[1]
read = lambda name: json.loads((HERE / name).read_text(encoding="utf-8"))
SETS = {"직접 쓴 문장": read("questions.json")[PART], "AI가 쓴 문장": read("questions_ai.json")[PART], "없는 직무": [[t, None] for t in read("questions.json")["없는 직무"][PART]]}


def ask(row):
    start = time.perf_counter()
    got = [x["id"] for x in search.jobs(row[0])]
    return row[0], row[1], got, time.perf_counter() - start


if __name__ == "__main__":
    with ThreadPoolExecutor(5) as pool:
        for name, rows in SETS.items():
            out = list(pool.map(ask, rows))
            wrong = [(t, j, g) for t, j, g, _ in out if (g[:1] != [j] if j else g)]
            top3 = "" if name == "없는 직무" else f", 세 개 안 {sum(j in g for _, j, g, _ in out)}"
            print(f"{PART} {name}: {len(out) - len(wrong)}/{len(out)}{top3}, 평균 {sum(x[3] for x in out) / len(out):.2f}초", "| 틀림:", wrong)
