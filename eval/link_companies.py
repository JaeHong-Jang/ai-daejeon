"""회사 이름과 업종을 함께 보고 회사마다 맞는 직무를 고른다. 정부 자료의 업종 코드가 틀린 회사가 많아서다
(예: 한국생명공학연구원과 큐로셀이 '인문 및 사회과학 연구개발업'). 결과는 eval/links_<모델>.json.

실행: python eval/link_companies.py [모델]   (키 필요, 회사 60곳에 1번 호출)
"""
import json
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Literal

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))

from dotenv import load_dotenv  # noqa: E402

load_dotenv(HERE.parent / "server" / ".env")

from pydantic import BaseModel  # noqa: E402

from server.data import COMPANIES, JOBS  # noqa: E402
from server.extract import claude  # noqa: E402

TARGET = [j for j in JOBS if j != "business_support"]  # 사무직은 어느 회사에나 있어 따로 고르지 않는다


class Row(BaseModel):
    no: int
    core: list[Literal[tuple(TARGET)]]
    some: list[Literal[tuple(TARGET)]]


class Rows(BaseModel):
    rows: list[Row]


def key(c):
    return f"{c['plain']}|{c['industry']}"


def ask(part, model):
    listed = "\n".join(f"{i}. {n.split('|')[0]} — 등록 업종: {n.split('|')[1]}" for i, n in part)
    jobs = "\n".join(f"- {i}: {JOBS[i]['이름']}" for i in TARGET)
    prompt = f"""대전에 있는 직원 10명 이상 회사입니다. 회사마다 아래 직무의 신입을 뽑을 만한지 고릅니다.
{jobs}

- core: 그 직무가 회사가 하는 일의 중심이다. some: 중심은 아니지만 그 직무 자리가 회사에 흔히 있다. 드물거나 관계없는 직무는 적지 않는다.
- 등록 업종은 틀린 경우가 많다. 아는 회사거나 이름에서 하는 일이 분명하면 이름을 믿고, 모르는 회사면 등록 업종만 보고 고른다. 추측으로 넓히지 않는다.
- research_admin은 정부 연구과제를 많이 하는 연구기관, 대학, 공공기관, 산학협력단에만 고른다.
- quality_control은 물건을 만들거나 시험·검사를 하는 회사에 고른다. 도매업과 소매업은 아니다.
- 모든 번호를 빠짐없이 적는다. 맞는 직무가 없으면 두 목록을 비운다.

{listed}"""
    for wait in (3, 6, 12, 20, 0):
        try:
            got = claude(model, effort="low", max_tokens=12000, timeout=100).with_structured_output(Rows, method="json_schema").invoke(prompt)
            names = dict(part)
            return {names[r.no]: {"core": r.core, "some": [j for j in r.some if j not in r.core]} for r in got.rows if r.no in names}
        except Exception as e:
            if "429" not in str(e) or not wait:
                raise
            time.sleep(wait)


if __name__ == "__main__":
    model = sys.argv[1] if len(sys.argv) > 1 else "claude-opus-5-5"
    names = list(enumerate(sorted({key(c) for c in COMPANIES})))
    out = {}
    with ThreadPoolExecutor(6) as pool:
        for got in pool.map(lambda p: ask(p, model), [names[i:i + 60] for i in range(0, len(names), 60)]):
            out.update(got)
    (HERE / f"links_{model}.json").write_text(json.dumps(out, ensure_ascii=False, indent=0, sort_keys=True), encoding="utf-8")
    print(model, len(names), "빠짐", len(names) - len(out))
