"""server/API.md의 약속과 핵심 흐름."""
import base64
import gzip

import pytest

from server import cv
from server.data import COMPANIES

FIELDS = {"id", "name", "industry", "gu", "dong", "members", "size", "hires", "leaves", "net", "cells", "band", "cells_before",
          "salary", "badges", "prefs", "prefs_hit"}


def ask(a, **more):
    return {"job_id": a["job"]["id"], "have": [s["name"] for s in a["skills"]], "experience": a["experience"], **more}


@pytest.fixture(scope="module")
def backend(api):
    lines = api.post("/api/cv", data={"sample": "backend"}).json()["lines"]
    return api.post("/api/analyze", json={"lines": lines, "job_id": "backend_web"}).json()


def test_health(api):
    r = api.get("/api/health").json()
    assert r["ok"] and r["companies"] == len(COMPANIES) and r["base_month"] == "2026-10"


def test_core_loop(api, backend):
    """올리기 → 역량 → 회사 → 부족한 역량 체크 → 칸이 오른다."""
    assert backend["mode"] == "rule" and backend["model"] is None
    assert "SQL" in {m["name"] for m in backend["missing"]}
    r = api.post("/api/matches", json=ask(backend, prefs=["growth", "near"], gu="유성구")).json()
    assert r["companies"] and FIELDS <= set(r["companies"][0])
    rose = 0
    for c in r["companies"][:20]:
        g = api.post("/api/gap", json=ask(backend, id=c["id"])).json()
        top = g["gaps"][0]
        after = api.post("/api/company", json=ask(backend, id=c["id"], added=[top["name"]])).json()
        assert g["cells"] == c["cells"] == after["cells_before"]
        assert after["cells"] == top["to_cells"] and after["band"] == top["to_band"]
        rose += after["cells"] > after["cells_before"]
    assert rose > 0


def test_same_cells_in_list_and_detail(api, backend):
    body = ask(backend, added=["SQL"])
    for c in api.post("/api/matches", json=body).json()["companies"][:10]:
        d = api.post("/api/company", json={**body, "id": c["id"]}).json()
        assert (d["cells"], d["band"], d["salary"]) == (c["cells"], c["band"], c["salary"])


def test_passers_are_labelled_sample(api, backend):
    c = api.post("/api/matches", json=ask(backend)).json()["companies"][0]
    p = api.post("/api/company", json=ask(backend, id=c["id"])).json()["passers"]
    assert p["sample"] is True and "예시" in p["group"]


@pytest.mark.parametrize("path,body", [
    ("/api/analyze", {"lines": [{"n": 1, "text": "가"}], "job_id": "없는직무"}),
    ("/api/matches", {"job_id": "없는직무"}),
    ("/api/company", {"job_id": "backend_web", "id": -1}),
    ("/api/matches", {"job_id": "backend_web", "prefs": ["a"]}),
    ("/api/analyze", {"lines": [], "job_id": "backend_web"}),
])
def test_errors_are_readable(api, path, body):
    r = api.post(path, json=body)
    assert 400 <= r.status_code < 500
    assert isinstance(r.json()["detail"], str)


@pytest.mark.parametrize("name,blob", [("a.pdf", b"not a pdf"), ("a.docx", b"no"), ("a.hwp", b"x" * 100), ("a.txt", b""), ("a.txt", b"x" * (5 * 1024 * 1024 + 1))])
def test_bad_files(api, name, blob):
    r = api.post("/api/cv", files={"file": (name, blob)})
    assert r.status_code == 422 and isinstance(r.json()["detail"], str)


def test_long_paste_without_line_breaks(api):
    """줄바꿈 없이 붙여 넣은 이력서도 분석까지 가야 한다."""
    r = api.post("/api/cv", data={"text": "Spring Boot로 REST API를 만들었습니다. " * 120})
    assert r.status_code == 200
    a = api.post("/api/analyze", json={"lines": r.json()["lines"], "job_id": "backend_web"})
    assert a.status_code == 200, a.text[:200]


@pytest.mark.parametrize("text,want", [
    ("서버 개발하고 싶어요", "backend_web"), ("웹 개발자", "backend_web"), ("반도체 공정 엔지니어", "semiconductor_process"),
    ("로봇 설계", "mechanical_robot"), ("데이터 분석", "data_ai"), ("AI 개발자", "data_ai"), ("인공지능", "data_ai"),
    ("신약 연구", "bio_pharma_research"), ("제약 회사 연구원", "bio_pharma_research"), ("품질 관리", "quality_control"),
    ("연구소 행정", "research_admin"), ("회계 사무", "business_support"),
])
def test_job_search(api, text, want):
    jobs = api.post("/api/job", json={"text": text}).json()["jobs"]
    assert jobs and jobs[0]["id"] == want


def test_maker_sample_takes_the_first_place_only_when_present(api, monkeypatch):
    ids = lambda: [s["id"] for s in api.get("/api/options").json()["samples"]]
    monkeypatch.setitem(cv.SAMPLES, "maker", ("없는 파일.md", *cv.SAMPLES["maker"][1:]))
    monkeypatch.delenv("MAKER_CV_B64", raising=False)
    assert ids() == ["backend", "mechanical"] and api.post("/api/cv", data={"sample": "maker"}).status_code == 404
    text = "# 이력서\n\n- Python으로 데이터 수집 프로그램을 만들고 결과를 정리했습니다"
    monkeypatch.setenv("MAKER_CV_B64", base64.b64encode(gzip.compress(text.encode())).decode())
    assert ids() == ["maker", "mechanical"] and api.post("/api/cv", data={"sample": "maker"}).status_code == 200
    assert api.post("/api/cv", data={"sample": "backend"}).status_code == 200
    monkeypatch.setenv("MAKER_CV_B64", "깨진 값")
    assert ids() == ["backend", "mechanical"]
