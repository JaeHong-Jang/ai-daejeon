"""부족한 이유. 무엇을 채우면 몇 칸 오르는지는 코드가 계산하고, AI는 문장만 다듬는다."""
import json
import logging
import re
from pathlib import Path

from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel, Field

from .ai import ai_allowed, claude, run
from .data import CERTS, JOBS, requirements
from .match import band, cells, cut, score
from .private import hide

log = logging.getLogger("uvicorn.error")
FORBIDDEN = json.loads((Path(__file__).resolve().parent.parent / "harness/policies/forbidden-phrases.json").read_text(encoding="utf-8"))["표현"]


class Line(BaseModel):
    name: str
    text: str = Field(description="한 문장, 60자 이내")


class Words(BaseModel):
    summary: str = Field(description="두 문장. 지금 위치와 가장 먼저 채울 것")
    strengths: list[Line]
    gaps: list[Line] = Field(description="각 역량을 채우는 구체적인 다음 행동 하나")


PROMPT = ChatPromptTemplate.from_messages([
    ("system", """대학생의 모의지원 결과를 쉬운 존댓말로 설명합니다.
- 주어진 결과에 있는 숫자와 사실만 씁니다. 숫자를 새로 만들지 않습니다.
- 합격이나 불합격을 약속하지 않습니다. 회사가 무엇을 원한다고 단정하지 않습니다.
- '공고'라는 말을 쓰지 않습니다. 요건은 이 회사가 아니라 같은 직무의 공개 자료에서 온 것입니다.
- 다음 행동은 재학생이 몇 주 안에 시작할 수 있는 일 하나로 씁니다. 특정 강의나 기관 이름은 쓰지 않습니다."""),
    ("human", "{facts}"),
])


def _action(name):
    if name in CERTS:
        return f"{name} 시험 일정을 확인하고 원서를 접수하세요."
    return f"{name}: 작은 프로젝트에서 직접 해 보고, 무엇을 했는지 한 줄로 이력서에 적으세요."


def _numbers(text):
    return set(re.findall(r"\d+(?:\.\d+)?", text.replace(",", "")))


def _strengths(reqs, have, evidence):
    best = sorted((r for r in reqs if r["name"] in have), key=lambda r: (r["group"] != "required", -r["weight"]))[:3]
    return [{"name": r["name"], "quote": evidence.get(r["name"], ""), "text": f"{'필수' if r['group'] == 'required' else '우대'} 역량이고 이력서에서 근거를 찾았습니다."} for r in best]


def _gaps(reqs, job_id, owned, exp, line, n):
    """아직 없는 역량을 하나씩 채워 보고 점수가 많이 오르는 것부터 셋."""
    out = []
    for r in reqs:
        if r["name"] not in owned:
            after = score(job_id, [*owned, r["name"]], exp)
            m = cells(after["total"], line, after["gate"])
            out.append((after["total"], {**{k: r[k] for k in ("name", "group", "requirement", "source_url", "course")}, "gain": m - n, "to_cells": m,
                                         "to_band": band(m), "action": _action(r["name"])}))
    return [g for _, g in sorted(out, key=lambda x: -x[0])[:3]]


def report(c, job_id, have, exp, added, evidence):
    line, _ = cut(job_id, c)
    reqs, owned = requirements(JOBS[job_id]), {*have, *added}
    now = score(job_id, owned, exp)
    n = cells(now["total"], line, now["gate"])
    gaps = _gaps(reqs, job_id, owned, exp, line, n)
    need = [r for r in reqs if r["group"] == "required"]
    summary = f"필수 역량 {len(need)}개 중 {sum(r['name'] in owned for r in need)}개가 확인되어 지금은 {n}칸({band(n)})입니다."
    if gaps:
        summary += f" 먼저 채울 것은 {gaps[0]['name']}입니다."
    out = {"mode": "rule", "cells": n, "band": band(n), "summary": summary, "strengths": _strengths(reqs, have, evidence), "gaps": gaps}
    return _polish(out, c, job_id) if ai_allowed() else out


def _polish(out, c, job_id):
    facts = json.dumps({
        "직무": JOBS[job_id]["이름"], "회사": c["name"], "지금": f"{out['cells']}칸 {out['band']}", "요약": out["summary"],
        "강점": [{"역량": s["name"], "이력서 문장": hide(s["quote"][:300])} for s in out["strengths"]],
        "보완": [{"역량": g["name"], "직무 공통 요건": g["requirement"], "채우면": f"{g['to_cells']}칸 {g['to_band']}"} for g in out["gaps"]],
    }, ensure_ascii=False)
    try:
        chain = PROMPT | claude(effort="low", max_tokens=3000).with_structured_output(Words, method="json_schema")
        w = run(chain, {"facts": facts}, 25)
    except Exception as e:
        log.warning("AI 설명 실패, 정해 둔 문장을 씁니다: %s", type(e).__name__)
        return out
    # 없던 숫자나 합격을 약속하는 표현이 나오면 정해 둔 문장을 쓴다
    ok = lambda t: bool(t.strip()) and _numbers(t) <= _numbers(facts) and not any(f in t for f in FORBIDDEN)
    if ok(w.summary):
        out["summary"] = w.summary
    for items, lines, key in ((out["strengths"], w.strengths, "text"), (out["gaps"], w.gaps, "action")):
        said = {x.name: x.text for x in lines}
        for it in items:
            if ok(said.get(it["name"], "")):
                it[key] = said[it["name"]]
    return {**out, "mode": "ai"}
