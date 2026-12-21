"""대전 모의지원 서버. 화면 파일과 API를 한 주소에서 내보낸다."""
from pathlib import Path
from typing import Literal

from dotenv import load_dotenv
from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

load_dotenv(Path(__file__).with_name(".env"))

from . import ai, company, cv, extract, gap, match, search  # noqa: E402  (.env를 먼저 읽는다)
from .data import BASE_MONTH, BY_ID, COMPANIES, JOBS  # noqa: E402

app = FastAPI(title="대전 모의지원")
DIST = Path(__file__).resolve().parent.parent / "web" / "dist"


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
    papers: int = 0


class Ask(BaseModel):
    job_id: str
    have: list[str] = []
    experience: Experience = Experience()
    prefs: list[Literal["balance", "mood", "salary", "growth", "stable", "near"]] = Field([], max_length=6)
    gu: str = ""
    gus: list[str] = Field([], max_length=5)
    min_salary: int = Field(0, ge=0, le=20000)
    must: bool = False
    added: list[str] = []
    sort: Literal["cells", "salary", "prefs", "growth"] = "cells"
    q: str = Field("", max_length=50)
    band: Literal["", "안정", "적정", "소신", "도전", "위험"] = ""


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
    return {"ok": True, "companies": len(COMPANIES), "base_month": BASE_MONTH, "ai": ai.ai_ready(), "model": ai.model_name()}


@app.get("/api/options")
def options():
    return {
        "jobs": [{"id": i, "name": j["이름"]} for i, j in JOBS.items()],
        "prefs": [{"id": i, "label": label} for i, label in match.PREFS.items()],
        "gus": ["유성구", "서구", "대덕구", "중구", "동구"],
        "samples": [{"id": i, "title": t, "job_id": j} for i, (_, t, j) in cv.SAMPLES.items()
                    if cv.sample(i) and not (i == "backend" and cv.sample("maker"))],  # 만든 사람 이력서가 있으면 컴퓨터공학과 예시 자리에 넣는다
    }


@app.post("/api/cv")
def read_cv(file: UploadFile | None = File(None), text: str = Form(""), sample: str = Form("")):
    try:
        if sample:
            if not (found := cv.sample(sample)):
                raise HTTPException(404, "예시 이력서를 찾지 못했습니다.")
            lines = cv.read(*found)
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
    return match.matches(a.job_id, a.have, a.experience.model_dump(), a.prefs, a.gu, a.added, a.sort, a.q, a.band, a.gus, a.min_salary, a.must)


@app.post("/api/company")
def one_company(a: AskOne):
    return company.detail(company_of(a), a.job_id, a.have, a.experience.model_dump(), a.prefs, a.gu, a.added)


@app.post("/api/gap")
def why(a: AskOne):
    return gap.report(company_of(a), a.job_id, a.have, a.experience.model_dump(), a.added, a.evidence)


if DIST.exists():
    app.mount("/", StaticFiles(directory=DIST, html=True), name="web")
