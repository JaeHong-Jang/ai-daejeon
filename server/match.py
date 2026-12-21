"""칸 계산. 숫자는 모두 여기서 코드로 만든다."""
from . import salary
from .data import JOBS, POOL, SORTED, rank, requirements

PREFS = {"balance": "칼퇴·워라밸", "mood": "분위기", "salary": "연봉", "growth": "성장 중", "stable": "안정", "near": "집 가까움"}


def score(job_id, have, exp):
    """내 점수(0~100) = 필수 50 + 우대 20 + 경험 20 + 자격·수상 10."""
    have = set(have)
    parts = {}
    for g in ("required", "preferred"):
        reqs = [r for r in requirements(JOBS[job_id]) if r["group"] == g]
        parts[g] = 100 * sum(r["weight"] for r in reqs if r["name"] in have) / sum(r["weight"] for r in reqs)
    need = JOBS[job_id]["경험기준"]["프로젝트수"]
    parts["experience"] = min(1, exp["projects"] / need) * 60 + (40 if exp["interns"] else 0)
    parts["certs"] = min(100, (60 if exp["certs"] else 0) + (40 if exp["awards"] else 0))
    total = parts["required"] * 0.5 + parts["preferred"] * 0.2 + parts["experience"] * 0.2 + parts["certs"] * 0.1
    return {"total": round(total, 1), **{k: round(v, 1) for k, v in parts.items()}, "gate": parts["required"] < 50}


def cut(job_id, c):
    """회사 합격선(50~100). 규모, 평균 연봉, 상장·공공 여부, 최근 자료 달의 채용 비율로 정한다."""
    s = SORTED[job_id]
    size, pay = rank(s["members"], c["members"]), rank(s["avg"], c["avg"])
    fame = 1.0 if c["listed"] or c["public"] else 0.0
    hire = rank(s["hire"], c["hires"] / c["members"])
    level = 0.35 * size + 0.35 * pay + 0.15 * fame + 0.15 * (1 - hire)
    top = lambda v: f"상위 {max(1, round((1 - v) * 100))}%" if v >= 0.5 else f"하위 {max(1, round(v * 100))}%"
    factors = [
        {"label": "회사 규모", "level": round(size, 2), "text": f"{c['members']:,}명, 이 직무 관련 대전 회사 중 {top(size)}"},
        {"label": "평균 연봉", "level": round(pay, 2), "text": f"{c['avg']:,}만 원(추정), {top(pay)}"},
        {"label": "상장·공공", "level": fame, "text": "상장사 또는 공공기관이라 지원자가 몰립니다" if fame else "해당 없음"},
        {"label": "채용 문", "level": round(1 - hire, 2), "text": f"10월 {c['hires']}명 입사" + (", 많이 뽑는 편이라 문턱이 낮습니다" if hire > 0.8 else "")},
    ]
    return round(50 + 50 * level, 1), factors


def cells(total, line, gate):
    n = max(1, min(10, round(5.5 + (total - line) / 5)))
    return min(n, 4) if gate else n


def band(n):
    return "안정" if n >= 8 else "적정" if n >= 6 else "소신" if n >= 4 else "도전"


def preference(pid, c, job_id, gu):
    if pid == "balance":
        why = " · ".join(b for b in ("가족친화인증", "청년일자리 강소기업") if b in c["badges"])
        return bool(why), f"{why}을 받은 회사입니다" if why else "확인할 수 있는 인증이 없습니다"
    if pid == "mood":
        rate = 100 * c["leaves"] / c["members"]
        return rate <= 1.5, f"10월 퇴사 {c['leaves']}명({rate:.1f}%)" + (", 적은 편입니다" if rate <= 1.5 else "")
    if pid == "salary":
        p = rank(SORTED[job_id]["avg"], c["avg"])
        return p >= 0.7, f"평균 연봉 추정이 이 직무 회사 중 상위 {max(1, round((1 - p) * 100))}%" if p >= 0.7 else "평균 연봉 추정이 상위 30%에 들지 않습니다"
    if pid == "growth":
        return c["net"] > 0, f"10월에 {c['net']}명 늘었습니다" if c["net"] > 0 else f"10월 순증 {c['net']}명"
    if pid == "stable":
        ok = c["years"] >= 10 and (c["listed"] or c["public"] or c["members"] >= 100)
        return ok, f"업력 {c['years']:.0f}년, {c['members']:,}명"
    return c["gu"] == gu, f"{c['gu']}에 있습니다"


def card(c, job_id, before, after, prefs, gu):
    line, _ = cut(job_id, c)
    n = cells(after["total"], line, after["gate"])
    hits = []
    for p in prefs:
        hit, why = preference(p, c, job_id, gu)
        hits.append({"id": p, "label": PREFS[p], "hit": hit, "why": why})
    keys = ("id", "name", "industry", "gu", "dong", "members", "size", "hires", "leaves", "net", "badges")
    return {
        **{k: c[k] for k in keys}, "cells": n, "band": band(n), "cells_before": cells(before["total"], line, before["gate"]),
        "salary": salary.estimate(c), "prefs": hits, "prefs_hit": sum(h["hit"] for h in hits), "_gap": after["total"] - line,
    }


SORTS = {
    "cells": lambda x: (-x["cells"], -x["prefs_hit"], -x["salary"]["avg"]),
    "salary": lambda x: (-x["salary"]["avg"], -x["cells"]),
    "prefs": lambda x: (-x["prefs_hit"], -x["cells"], -x["salary"]["avg"]),
    "growth": lambda x: (-x["net"], -x["cells"]),
}


def matches(job_id, have, exp, prefs, gu, added, sort, q, only=""):
    before, after = score(job_id, have, exp), score(job_id, [*have, *added], exp)
    found = [card(c, job_id, before, after, prefs, gu) for c in POOL[job_id] if q.strip().lower() in c["name"].lower()]
    found.sort(key=SORTS[sort])
    bands = {b: 0 for b in ("안정", "적정", "소신", "도전")}
    for x in found:
        bands[x["band"]] += 1
        x.pop("_gap")
    shown = [x for x in found if x["band"] == only] if only else found
    return {"score": after, "total": len(found), "bands": bands, "companies": shown[:60]}
