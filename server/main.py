"""대전 모의지원 서버. 화면 파일과 API를 한 주소에서 내보낸다."""
from pathlib import Path
from typing import Literal
from urllib.parse import quote_plus

from dotenv import load_dotenv
from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

load_dotenv(Path(__file__).with_name(".env"))

from . import cv, extract, gap, match, salary, search  # noqa: E402  (.env를 먼저 읽는다)
from .data import BASE_MONTH, BY_ID, COMPANIES, DIR, JOBS, PASSERS, POOL, requirements  # noqa: E402

app = FastAPI(title="대전 모의지원")
DIST = Path(__file__).resolve().parent.parent / "web" / "dist"
SOURCES = [
    {"label": "국민연금 가입 사업장 내역 2026년 10월", "url": "https://www.data.go.kr/data/15083277/fileData.do"},
    {"label": "KRX KIND 상장법인목록", "url": "https://kind.krx.co.kr/corpgeneral/corpList.do?method=loadInitPage"},
]

ALIO = {"label": "알리오 신규채용·신입 초임 공시", "url": "https://www.alio.go.kr/statistics/statisticsDownload.do"}


class Line(BaseModel):
    n: int
    page: int = 1
    text: str = Field(max_length=2000)
    kind: str = "p"


class Analyze(BaseModel):
    lines: list[Line] = Field(min_length=1, max_length=600)
    job_id: str


class Experience(BaseModel):
    projects: int = 0
    interns: int = 0
    certs: list[str] = []
    awards: int = 0


class Ask(BaseModel):
    job_id: str
    have: list[str] = []
    experience: Experience = Experience()
    prefs: list[Literal["balance", "mood", "salary", "growth", "stable", "near"]] = Field([], max_length=3)
    gu: str = ""
    added: list[str] = []
    sort: Literal["cells", "salary", "prefs", "growth"] = "cells"
    q: str = Field("", max_length=50)
    band: Literal["", "안정", "적정", "소신", "도전"] = ""


class AskOne(Ask):
    id: int
    evidence: dict[str, str] = {}


class JobText(BaseModel):
    text: str = Field(max_length=200)


def job_of(jid):
    if jid not in JOBS:
        raise HTTPException(404, "모르는 직무입니다.")
    return JOBS[jid]


def company_of(a):
    job_of(a.job_id)
    if a.id not in BY_ID:
        raise HTTPException(404, "회사를 찾지 못했습니다.")
    return BY_ID[a.id]


@app.exception_handler(RequestValidationError)
def bad_input(_request, _error):
    return JSONResponse({"detail": "보낸 내용을 확인해 주세요."}, 422)


@app.get("/api/health")
def health():
    return {"ok": True, "companies": len(COMPANIES), "base_month": BASE_MONTH, "ai": extract.ai_ready(), "model": extract.model_name()}


@app.get("/api/options")
def options():
    return {
        "jobs": [{"id": i, "name": j["이름"]} for i, j in JOBS.items()],
        "prefs": [{"id": i, "label": label} for i, label in match.PREFS.items()],
        "gus": ["유성구", "서구", "대덕구", "중구", "동구"],
        "samples": [{"id": i, "title": t, "job_id": j} for i, (_, t, j) in cv.SAMPLES.items()],
    }


@app.post("/api/cv")
def read_cv(file: UploadFile | None = File(None), text: str = Form(""), sample: str = Form("")):
    try:
        if sample:
            if sample not in cv.SAMPLES:
                raise HTTPException(404, "예시 이력서를 찾지 못했습니다.")
            name = cv.SAMPLES[sample][0]
            lines = cv.read(name, (DIR / "sample_cvs" / name).read_bytes())
        elif file:
            lines = cv.read(file.filename or "", file.file.read(cv.LIMIT + 1))
        else:
            lines = cv.read("붙여넣기.txt", text.encode())
    except cv.CvError as e:
        raise HTTPException(422, str(e)) from e
    return {"title": lines[0]["text"][:60], "sample": bool(sample), "lines": lines}


@app.post("/api/job")
def find_job(a: JobText):
    return {"jobs": search.jobs(a.text)}


@app.post("/api/analyze")
def analyze(a: Analyze):
    job_of(a.job_id)
    return extract.analyze([x.model_dump() for x in a.lines], a.job_id)


@app.post("/api/matches")
def matches(a: Ask):
    job_of(a.job_id)
    return match.matches(a.job_id, a.have, a.experience.model_dump(), a.prefs, a.gu, a.added, a.sort, a.q, a.band)


@app.post("/api/company")
def company(a: AskOne):
    c, exp = company_of(a), a.experience.model_dump()
    before, after = match.score(a.job_id, a.have, exp), match.score(a.job_id, [*a.have, *a.added], exp)
    line, factors = match.cut(a.job_id, c)
    one = match.card(c, a.job_id, before, after, a.prefs, a.gu)
    one.pop("_gap")
    people, owned = PASSERS[a.job_id], {*a.have, *a.added}
    bars = [{"name": r["name"], "rate": round(sum(r["name"] in p["have"] for p in people) / len(people), 2), "mine": r["name"] in owned} for r in requirements(JOBS[a.job_id])]
    signals = [
        {"label": "2026년 10월 입사", "value": f"{c['hires']}명"}, {"label": "2026년 10월 퇴사", "value": f"{c['leaves']}명"},
        {"label": "직원 수", "value": f"{c['members']:,}명"}, {"label": "업력", "value": f"{c['years']:.0f}년"},
    ]
    if c["official"]:
        signals.append({"label": "2025년 정규직 채용", "value": f"{c['official']['hires']}명 (기관 전체)"})
    return {
        **one,
        "cut": {"line": line, "mine": after["total"], "factors": factors},
        "salary_basis": salary.basis(c),
        "signals": signals,
        "passers": {"sample": True, "n": len(people), "group": f"{JOBS[a.job_id]['이름']} 예시 표본", "bars": bars},
        "search_url": "https://search.naver.com/search.naver?query=" + quote_plus(f"{c['plain']} 채용"),
        "sources": SOURCES + [ALIO] if c["official"] else SOURCES,
    }


@app.post("/api/gap")
def why(a: AskOne):
    return gap.report(company_of(a), a.job_id, a.have, a.experience.model_dump(), a.added, a.evidence)


if DIST.exists():
    app.mount("/", StaticFiles(directory=DIST, html=True), name="web")
