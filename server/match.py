"""칸 계산. 숫자는 모두 여기서 코드로 만든다."""
from . import salary
from .data import JOBS, POOL, SORTED, rank, requirements

PREFS = {"balance": "칼퇴·워라밸", "mood": "분위기", "salary": "연봉 상위권", "growth": "성장 중", "stable": "안정", "near": "집 가까움"}


def score(job_id, have, exp):
    """내 점수(0~100) = 필수 50 + 우대 20 + 경험 20 + 자격 6 + 수상·논문 4."""
    have = set(have)
    parts = {}
    for g in ("required", "preferred"):
        reqs = [r for r in requirements(JOBS[job_id]) if r["group"] == g]
        parts[g] = 100 * sum(r["weight"] for r in reqs if r["name"] in have) / sum(r["weight"] for r in reqs)
    need = JOBS[job_id]["경험기준"]["프로젝트수"]
    parts["experience"] = min(1, exp["projects"] / need) * 60 + (40 if exp["interns"] else 0)
    parts["certs"] = min(100, (60 if exp["certs"] else 0) + (40 if exp["awards"] or exp.get("papers") else 0))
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
        {"label": "평균 연봉", "level": round(pay, 2), "text": f"전 직원 평균 {c['avg']:,}만 원(추정), {top(pay)}"},
        {"label": "상장·공공", "level": fame, "text": "상장사 또는 공공기관이라 지원자가 몰립니다" if fame else "해당 없음"},
        {"label": "채용 문", "level": round(1 - hire, 2), "text": f"10월 {c['hires']}명 입사" + (", 많이 뽑는 편이라 문턱이 낮습니다" if hire > 0.8 else "")},
    ]
    return round(50 + 50 * level, 1), factors


def cells(total, line, gate):
    n = max(1, min(10, round(5.5 + (total - line) / 5)))
    return min(n, 4) if gate else n


def band(n):
    return "안정" if n >= 8 else "적정" if n >= 6 else "소신" if n >= 4 else "도전" if n >= 2 else "위험"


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
        **{k: c[k] for k in keys}, "cells": n, "band": band(n), "line": line, "cells_before": cells(before["total"], line, before["gate"]),
        "salary": salary.estimate(c), "prefs": hits, "prefs_hit": sum(h["hit"] for h in hits),
    }


SORTS = {
    "cells": lambda x: (-x["cells"], -x["prefs_hit"], -x["salary"]["avg"]),
    "salary": lambda x: (-x["salary"]["avg"], -x["cells"]),
    "prefs": lambda x: (-x["prefs_hit"], -x["cells"], -x["salary"]["avg"]),
    "growth": lambda x: (-x["net"], -x["cells"]),
}


BANDS = ("안정", "적정", "소신", "도전", "위험")
GOOD = BANDS[:2]
PAY = (2400, 2600, 2800, 3000, 3200, 3500, 4000, 4500, 5000, 5500, 6000, 7000)  # 화면의 희망 연봉 단계(만 원)와 같다
FEW = 5  # 맞는 회사가 이보다 적으면 무엇을 풀면 되는지 함께 알려 준다


def misses(x, gus, min_salary, must):
    """이 회사가 못 맞춘 조건."""
    out = []
    if gus and x["gu"] not in gus:
        out.append(f"{x['gu']}에 있음")
    if min_salary and x["reach"] < min_salary:
        out.append(f"연봉 {x['reach']:,}만 원까지" if x["reach"] else "연봉 확인 안 됨")
    if must:
        out += [f"{h['label']} 확인 안 됨" for h in x["prefs"] if not h["hit"]]
    return out


def relax(pool, prefs, gus, min_salary, must):
    """조건을 하나씩 풀었을 때 몇 곳이 되는지. 많이 늘어나는 순."""
    count = lambda *f: sum(not misses(x, *f) for x in pool)
    out = []
    if gus:
        out.append({"label": "대전 전체로 넓히기", "patch": {"gus": []}, "count": count([], min_salary, must)})
    if min_salary:
        rest = sorted((x["reach"] for x in pool if not misses(x, gus, 0, must)), reverse=True)
        lower = max((p for p in PAY if rest and p <= rest[min(FEW, len(rest)) - 1]), default=0)
        if 0 < lower < min_salary:
            out.append({"label": f"희망 연봉을 {lower:,}만 원으로 낮추기", "patch": {"min_salary": lower}, "count": count(gus, lower, must)})
    if must and prefs:
        out.append({"label": "조건은 정렬에만 쓰기", "patch": {"must": False}, "count": count(gus, min_salary, False)})
    now = count(gus, min_salary, must)
    out = sorted((r for r in out if r["count"] > now), key=lambda r: -r["count"])
    return out or [{"label": "조건 모두 풀기", "patch": {"gus": [], "min_salary": 0, "must": False}, "count": len(pool)}]


def boost(job_id, have, exp, added, pool):
    """하나만 더 채웠을 때 안정·적정 회사가 가장 많이 늘어나는 역량. 늘지 않으면 내 점수가 가장 많이 오르는 역량."""
    lines = [x["line"] for x in pool]

    def good(names):
        s = score(job_id, names, exp)
        return sum(band(cells(s["total"], line, s["gate"])) in GOOD for line in lines), s["total"]
    now = [*have, *added]
    gains = [(*good([*now, r["name"]]), r["name"]) for r in requirements(JOBS[job_id]) if r["name"] not in now]
    if not gains:
        return None
    to, _, name = max(gains)
    return {"name": name, "from": good(now)[0], "to": to}


def matches(job_id, have, exp, prefs, gu, added, sort, q, only="", gus=(), min_salary=0, must=False):
    before, after = score(job_id, have, exp), score(job_id, [*have, *added], exp)
    every = [{**card(c, job_id, before, after, prefs, gu), "reach": salary.reach(c)} for c in POOL[job_id]]
    every.sort(key=SORTS[sort])
    fits = [x for x in every if not misses(x, gus, min_salary, must)]
    pool, found = ([x for x in part if q.strip().lower() in x["name"].lower()] for part in (every, fits))
    bands = {b: 0 for b in BANDS}
    for x in found:
        bands[x["band"]] += 1
    shown = [x for x in found if x["band"] == only] if only else found
    short = len(found) < FEW and len(found) < len(pool)
    near = []
    if short:  # 조건에 가장 가까운 회사: 못 맞춘 조건이 적은 순
        near = [{**x, "missed": misses(x, gus, min_salary, must)} for x in pool if x not in found]
        near = sorted(near, key=lambda x: len(x["missed"]))[:5]
    return {
        "score": after, "pool": len(POOL[job_id]), "total": len(found), "bands": bands, "companies": shown[:60],
        "relax": relax(pool, prefs, gus, min_salary, must) if short else [], "near": near,
        "boost": boost(job_id, have, exp, added, fits or every),
    }
