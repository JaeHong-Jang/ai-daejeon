"""추출 시험용 가상 이력서를 만든다. 역량마다 상태를 먼저 정하고 그 상태대로 문장을 쓰게 하므로 정답을 미리 안다.

상태: 직접(이름이 나옴) · 뜻만(이름 없이 한 일만) · 함정(안 해 봄, 배울 계획, 팀원이 함, 과목만, 필기 합격) · 없음
개발 묶음은 항목형 이력서 24개, 최종 묶음은 문체가 다른 이력서 16개(자기소개서형, 짧은 메모형)다. 최종은 고칠 것을 다 고친 뒤에만 채점한다.
실행: python eval/make_cvs.py 개발|최종   (키 필요, 이력서 하나에 1번 호출)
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

from pydantic import BaseModel, Field  # noqa: E402

from server.data import CERTS, JOBS, VARIANTS, requirements  # noqa: E402
from server.extract import claude  # noqa: E402

TRAPS = ["써 보지 않았고 배울 계획이라고 쓴다", "다른 팀원이 맡았다고 쓴다", "수강 과목 이름으로만 나온다"]
STYLE = {
    3: "이력서와 자기소개서가 섞인 글입니다. 한 일은 2~3문장짜리 문단으로 쓰고 한 문단에 역량 두세 개를 섞습니다. 그런 줄의 skill에는 역량 이름을 쉼표로 이어 적습니다.",
    4: "급하게 쓴 이력서입니다. 조사와 서술어를 줄이고 영어 약자, 띄어쓰기 실수, 콤마로 이어 붙인 나열을 섞습니다. 한 줄에 역량이 여러 개면 skill에 쉼표로 이어 적습니다.",
}
CERT_TRAPS = ["필기만 합격했다고 쓴다", "시험을 준비 중이라고 쓴다"]


class Item(BaseModel):
    text: str = Field(description="이력서 한 줄 또는 한 문단")
    skill: str = Field(description="이 줄이 맡은 역량 이름. 없으면 빈 글자")


class Section(BaseModel):
    title: str
    items: list[Item]


class Cv(BaseModel):
    sections: list[Section]


def spec(job, rnd):
    out = {}
    for r in requirements(JOBS[job]):
        cert = r["name"] in CERTS
        state = rnd.choices(["직접", "뜻만", "함정", "없음"], [40, 0 if cert else 25, 20, 15])[0]
        out[r["name"]] = {"state": state, "how": rnd.choice(CERT_TRAPS if cert else TRAPS) if state == "함정" else "", "cert": cert}
    return out


def write(job, i):
    rnd = random.Random(f"{job}{i}")
    s, exp = spec(job, rnd), {"projects": rnd.randint(1, 3), "interns": rnd.randint(0, 1), "awards": rnd.randint(0, 2)}
    lines = []
    for name, x in s.items():
        words = ", ".join(VARIANTS.get(name, [name])[:10])
        if x["state"] == "직접":
            lines.append(f"- {name}: " + ("취득했다고 쓴다" if x["cert"] else f"본인이 직접 한 일로 쓰고 이름이나 다른 표기를 넣는다 ({words})"))
        elif x["state"] == "뜻만":
            lines.append(f"- {name}: 본인이 직접 한 일을 구체적으로 쓰되 다음 낱말은 하나도 쓰지 않는다: {words}. 읽는 사람은 이 역량임을 분명히 알 수 있어야 한다")
        elif x["state"] == "함정":
            lines.append(f"- {name}: {x['how']}. 본인이 할 줄 안다고 읽히면 안 된다")
    absent = [n for n, x in s.items() if x["state"] == "없음"]
    prompt = f"""한국 대학 4학년의 가상 이력서를 씁니다. 희망 직무는 {JOBS[job]['이름']}입니다. 실제 이력서처럼 자연스럽게 쓰고 사람 이름, 학교 이름, 연락처는 넣지 않습니다.

묶음 제목은 학력, 기술, 프로젝트, 경험, 자격증, 수상, 앞으로의 계획 가운데 필요한 것만 씁니다.
- 프로젝트는 정확히 {exp['projects']}개. 프로젝트마다 이름과 기간을 담은 줄을 "1. ", "2. "로 시작하고 그 아래에 한 일을 씁니다.
- 회사 인턴은 정확히 {exp['interns']}번. 교내 활동을 하나 넣어도 되지만 인턴이라고 쓰지 않습니다.
- 수상은 정확히 {exp['awards']}번.

아래 역량을 지시대로 한 줄씩 넣고 그 줄의 skill에 역량 이름을 적습니다. {STYLE.get(i, "한 줄에는 한 역량만 담습니다.")} 목록의 다른 역량까지 했다고 읽히지 않게 합니다.
{chr(10).join(lines)}

다음 역량은 이력서 어디에도 근거가 나오면 안 됩니다: {', '.join(absent) or '없음'}
직무와 무관한 평범한 줄도 4~6개 섞습니다."""
    cv = claude("claude-opus-5-5", effort="medium", max_tokens=12000, timeout=90).with_structured_output(Cv, method="json_schema").invoke(prompt)
    text = "\n\n".join(f"## {x.title}\n\n" + "\n".join(f"- {t.text}" if not t.text[:2] in ("1.", "2.", "3.") else f"### {t.text}" for t in x.items) for x in cv.sections)
    return {"id": f"{job}_{i}", "job": job, "answers": {n: x["state"] for n, x in s.items()}, "experience": exp,
            "lines": {n.strip(): t.text for x in cv.sections for t in x.items for n in t.skill.split(",") if n.strip()}, "text": text}


if __name__ == "__main__":
    part = sys.argv[1]
    with ThreadPoolExecutor(8) as pool:
        cvs = list(pool.map(lambda a: write(*a), [(j, i) for j in JOBS for i in {"개발": (0, 1, 2), "최종": (3, 4)}[part]]))
    (HERE / f"cvs_{part}.json").write_text(json.dumps(cvs, ensure_ascii=False, indent=1), encoding="utf-8")
    from collections import Counter
    print(len(cvs), Counter(s for c in cvs for s in c["answers"].values()))
