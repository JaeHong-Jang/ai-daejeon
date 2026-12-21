"""시작할 때 한 번 읽는 자료: 회사, 직무 요구 역량, 역량 표기 사전, 예시 표본."""
import csv
import json
import re
from bisect import bisect_right
from collections import defaultdict
from pathlib import Path

DIR = Path(__file__).resolve().parent.parent / "data" / "daejeon_jobs_20261221"
BASE_MONTH = "2026-10"


def _rows(name):
    with open(DIR / name, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def _json(name):
    return json.loads((DIR / name).read_text(encoding="utf-8"))


JOBS = {j["id"]: j for j in _json("job_profiles.json")}
PASSERS = _json("passers_sample.json")["표본"]
_skills = _rows("skills.csv")
VARIANTS = {r["표준역량"]: [r["표준역량"], *filter(None, r["다른표기"].split("|"))] for r in _skills}
CERTS = {r["표준역량"] for r in _skills if r["분류"] == "자격"}

# 회사 표의 업종 이름이 직무 자료와 다른 것을 맞춘다
CATEGORY = {"공공·단체": "공공", "전문서비스": "서비스", "도소매": "서비스", "금융": "서비스", "보건·복지": "서비스"}
SIZES = [(300, "300명 이상"), (100, "100~299명"), (50, "50~99명"), (30, "30~49명"), (10, "10~29명")]


# 알리오에 공시된 공공기관의 2025년 정규직 채용 인원과 신입 초임(기관 전체 기준)
OFFICIAL = {r["회사명(원문)"]: {"hires": int(r["정규직_2025"]), "pay": int(r["신입초임만원_2025"])} for r in _rows("public_hires.csv") if r["신입초임만원_2025"] not in ("", "0")}


def _company(i, r):
    n, monthly = int(r["가입자수"]), int(float(r["추정월보수(1인)"]))
    public = r["공공기관·출연연"]
    listed = r["상장(시장:종목코드)"]
    badges = []
    if listed:
        badges.append({"유가": "코스피", "코스닥": "코스닥", "코넥스": "코넥스"}.get(listed.split(":")[0], "") + " 상장")
    if public:
        badges.append("출연연" if "출연" in public else "공공기관")
    if r["가족친화인증"]:
        badges.append("가족친화인증")
    if r["청년일자리강소기업"]:
        badges.append("청년일자리 강소기업")
    if r["연구소기업"]:
        badges.append("연구소기업")
    if r["대기업집단"]:
        badges.append("대기업집단")
    if r["인원기준"].startswith("전국"):  # 본사에서 신고해 대전 인원을 따로 알 수 없는 회사
        badges.append("전국 인원 기준")
    return {
        "id": i, "name": r["회사명(원문)"].removesuffix(" [전국 인원]"), "plain": r["회사명(정규화)"], "industry": r["업종명"],
        "category": CATEGORY.get(r["업종대분류"], r["업종대분류"]), "gu": r["시군구"], "dong": r["법정동"],
        "members": n, "size": next(label for low, label in SIZES if n >= low),
        "hires": int(r["신규취득"]), "leaves": int(r["상실"]), "net": int(r["순증"]),
        "avg": int(r["추정연봉(만원)"]), "capped": monthly >= 6_300_000,
        "years": float(r["업력(년)"] or 0), "listed": bool(listed), "public": bool(public),
        "family": bool(r["가족친화인증"]), "youth": bool(r["청년일자리강소기업"]), "badges": badges,
        "official": OFFICIAL.get(r["회사명(원문)"]),
    }


COMPANIES = [
    _company(i, r)
    for i, r in enumerate(_rows("companies.csv"))
    if r["현장·용역사업장"] != "Y" and r["업종확인필요"] != "Y" and int(r["가입자수"] or 0) >= 10
]
BY_ID = {c["id"]: c for c in COMPANIES}

# 이름이 같은 법인이 여럿이면 가장 큰 곳에만 상장 표시를 남긴다
_top = {}
for _c in sorted((c for c in COMPANIES if c["listed"]), key=lambda c: -c["members"]):
    if _top.setdefault(_c["plain"], _c) is not _c:
        _c["listed"] = False
        _c["badges"] = [b for b in _c["badges"] if not b.endswith("상장")]


LINKS = _json("job_links.json")  # 업종 코드가 틀린 회사가 많아 회사마다 맞는 직무를 따로 골라 두었다


def _fits(company, job):
    key = f"{company['plain']}|{company['industry']}"
    if key in LINKS:
        return job["id"] in LINKS[key]
    if any(k in company["industry"] for k in job["관련업종키워드"]) or company["category"] in job["관련업종대분류"]:
        return True
    return job["id"] == "research_admin" and company["public"]


POOL = {jid: [c for c in COMPANIES if _fits(c, job)] for jid, job in JOBS.items()}


COURSES = _json("courses.json")  # 역량마다 배울 곳 하나. 링크는 이 파일에 있는 것만 쓰고 AI가 만들지 않는다


def requirements(job):
    """직무의 역량을 (이름, 묶음, 가중치, 근거 문장, 출처, 배울 곳)으로 편다."""
    return [
        {"name": x["역량"], "group": g, "weight": x["가중치"], "requirement": x["근거문장"], "source_url": x["출처URL"], "course": COURSES.get(x["역량"])}
        for g, key in (("required", "필수역량"), ("preferred", "우대역량"))
        for x in job[key]
    ]


def rank(sorted_values, v):
    """정렬된 값들 가운데 v 이하의 비율(0~1)."""
    return bisect_right(sorted_values, v) / len(sorted_values)


SORTED = {}
for _jid, _pool in POOL.items():
    SORTED[_jid] = {k: sorted(c[k] for c in _pool) for k in ("members", "avg")}
    SORTED[_jid]["hire"] = sorted(c["hires"] / c["members"] for c in _pool)

def tier(c):
    """경총 신입 평균표의 규모 구분: 300명 이상 0, 30~299명 1, 그 아래 2."""
    return 0 if c["members"] >= 300 else 1 if c["members"] >= 30 else 2


SAME_SIZE_AVG = defaultdict(list)
for _c in COMPANIES:
    if not _c["capped"]:
        SAME_SIZE_AVG[tier(_c)].append(_c["avg"])
SAME_SIZE_AVG = {k: sum(v) / len(v) for k, v in SAME_SIZE_AVG.items()}


def squeeze(text):
    return re.sub(r"\s+", "", text)
