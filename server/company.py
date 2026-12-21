"""회사 한 곳의 자세한 내용: 합격선 이유, 연봉 근거, 예시 표본, 출처."""
from urllib.parse import quote_plus

from . import match, salary
from .data import JOBS, PASSERS, requirements

SOURCES = [
    {"label": "국민연금 가입 사업장 내역 2026년 10월", "url": "https://www.data.go.kr/data/15083277/fileData.do"},
    {"label": "KRX KIND 상장법인목록", "url": "https://kind.krx.co.kr/corpgeneral/corpList.do?method=loadInitPage"},
]
ALIO = {"label": "알리오 신규채용·신입 초임 공시", "url": "https://www.alio.go.kr/statistics/statisticsDownload.do"}


def _passers(job_id, owned):
    people = PASSERS[job_id]
    bars = [{"name": r["name"], "rate": round(sum(r["name"] in p["have"] for p in people) / len(people), 2), "mine": r["name"] in owned} for r in requirements(JOBS[job_id])]
    return {"sample": True, "n": len(people), "group": f"{JOBS[job_id]['이름']} 예시 표본", "bars": bars}


def _signals(c):
    out = [
        {"label": "2026년 10월 입사", "value": f"{c['hires']}명"}, {"label": "2026년 10월 퇴사", "value": f"{c['leaves']}명"},
        {"label": "직원 수", "value": f"{c['members']:,}명"}, {"label": "업력", "value": f"{c['years']:.0f}년"},
    ]
    if c["official"]:
        out.append({"label": "2025년 정규직 채용", "value": f"{c['official']['hires']}명 (기관 전체)"})
    return out


def detail(c, job_id, have, exp, prefs, gu, added):
    before, after = match.score(job_id, have, exp), match.score(job_id, [*have, *added], exp)
    line, factors = match.cut(job_id, c)
    return {
        **match.card(c, job_id, before, after, prefs, gu),
        "cut": {"line": line, "mine": after["total"], "factors": factors},
        "salary_basis": salary.basis(c),
        "signals": _signals(c),
        "passers": _passers(job_id, {*have, *added}),
        "search_url": "https://search.naver.com/search.naver?query=" + quote_plus(f"{c['plain']} 채용"),
        "sources": SOURCES + [ALIO] if c["official"] else SOURCES,
    }
