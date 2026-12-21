"""직무 검색을 고치고 재는 데 쓸 두 가지를 만든다. 서로 다른 요청이라 한쪽이 다른 쪽을 보지 못한다.

words     직무마다 학생이 쓰는 말 → data/daejeon_jobs_20261221/job_words.json (서버 검색 자료에 더한다)
questions 직무마다 희망 직무 문장 → rag/questions_ai.json (절반은 개발, 절반은 최종)
"""
import json
import random
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))

from dotenv import load_dotenv  # noqa: E402

load_dotenv(HERE.parent / "server" / ".env")

from pydantic import BaseModel  # noqa: E402

from server.data import DIR, JOBS, requirements  # noqa: E402
from server.extract import claude  # noqa: E402


class Out(BaseModel):
    items: list[str]


ALL = "\n".join(f"- {j['이름']}: {', '.join(r['name'] for r in requirements(j))}" for j in JOBS.values())
ASK = {
    "words": """대학생이 희망 직무 칸에 적을 만한 낱말을 모읍니다. 직무 목록은 다음과 같습니다.
{all}

'{name}'에만 어울리고 다른 일곱 직무와는 헷갈리지 않는 낱말과 짧은 말을 60개 적습니다. 직업 이름, 하는 일, 전공 이름, 쓰는 도구, 만드는 물건, 일하는 곳, 흔한 줄임말을 고루 넣습니다. 2~12자로 짧게 씁니다.""",
    "questions": """직무 찾기 검색을 시험할 문장을 만듭니다. 직무 목록은 다음과 같습니다.
{all}

정답이 분명히 '{name}' 하나인 문장을 20개 적습니다. 대전에 사는 대학생이 희망 직무 칸에 실제로 칠 법한 말로 씁니다.
- 5개는 두세 낱말, 5개는 구어체 한 문장, 5개는 전공이나 해 본 일로 돌려 말하기, 5개는 회사나 만드는 물건으로 돌려 말하기.
- 직무 이름을 그대로 쓰지 않습니다. 서로 겹치지 않게 씁니다.""",
}


def ask(kind, jid, model):
    p = ASK[kind].format(all=ALL, name=JOBS[jid]["이름"])
    return [x.strip() for x in claude(model, effort="low", max_tokens=6000, timeout=80).with_structured_output(Out, method="json_schema").invoke(p).items]


if __name__ == "__main__":
    kind = sys.argv[1]
    model = {"words": "claude-sonnet-5-5", "questions": "claude-opus-5-5"}[kind]
    with ThreadPoolExecutor(4) as pool:
        got = dict(zip(JOBS, pool.map(lambda j: ask(kind, j, model), JOBS)))
    if kind == "words":
        (DIR / "job_words.json").write_text(json.dumps(got, ensure_ascii=False, indent=1), encoding="utf-8")
    else:
        out = {"개발": [], "최종": []}
        for j, xs in got.items():
            random.Random(j).shuffle(xs)
            out["개발"] += [[x, j] for x in xs[:len(xs) // 2]]
            out["최종"] += [[x, j] for x in xs[len(xs) // 2:]]
        (HERE / "questions_ai.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(kind, {j: len(x) for j, x in got.items()})
