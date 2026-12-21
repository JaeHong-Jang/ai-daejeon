"""근거: 이력서에 없는 문장은 버리고, 안 해 본 일은 인정하지 않는다."""
import json

import pytest
from conftest import lines_of

from server import cv, extract
from server.data import DIR

EXP = {"projects": 0, "interns": 0, "certs": [], "awards": 0}


def names(result):
    return {s["name"] for s in result["skills"]}


def check(lines, *found):
    return extract.check(lines, "backend_web", {"found": [{"name": n, "quote": q} for n, q in found], **EXP})


def test_invented_quote_is_dropped():
    r = check(lines_of("Spring Boot로 API를 만들었습니다"), ("SQL", "MySQL로 매출 쿼리를 작성했습니다"))
    assert names(r) == set()
    assert [d["name"] for d in r["dropped"]] == ["SQL"]
    assert "SQL" in {m["name"] for m in r["missing"]}


def test_quote_broken_by_line_wrap_is_found():
    lines = lines_of("REST API 18개를 설계", "하고 구현했습니다")
    r = check(lines, ("REST API", "REST API 18개를 설계하고 구현했습니다"))
    assert [e["n"] for e in r["skills"][0]["evidence"]] == [1, 2]
    assert [e["quote"] for e in r["skills"][0]["evidence"]] == ["REST API 18개를 설계", "하고 구현했습니다"]


def test_spacing_difference_is_found():
    assert names(check(lines_of("REST  API 18개를  설계했습니다"), ("REST API", "REST API 18개를 설계했습니다"))) == {"REST API"}


def test_unknown_skill_name_is_ignored():
    r = check(lines_of("요리를 잘합니다"), ("요리", "요리를 잘합니다"))
    assert names(r) == set() and r["dropped"] == []


def test_every_quote_is_in_its_line():
    for name in ("sample_cv_backend.md", "sample_cv_mechanical.md"):
        lines = cv.read(name, (DIR / "sample_cvs" / name).read_bytes())
        text = {x["n"]: x["text"] for x in lines}
        for job in ("backend_web", "mechanical_robot"):
            for s in extract.analyze(lines, job)["skills"]:
                assert s["evidence"]
                assert all(e["quote"] in text[e["n"]] for e in s["evidence"])


def test_rule_mode_does_not_invent_skills():
    """정답표에서 '근거 없음'인 역량을 사전 방식이 있다고 하면 안 된다."""
    wrong = []
    for item in json.loads((DIR / "model_eval" / "answers.json").read_text(encoding="utf-8"))["문항"]:
        lines = cv.read(item["cv"], (DIR / item["cv"]).read_bytes())
        got = names(extract.check(lines, item["직무"], extract.by_rule(lines, item["직무"])))
        wrong += [(item["cv"], k) for k, v in item["정답"].items() if v is None and k in got]
    assert wrong == []


@pytest.mark.parametrize("text", [
    "SQL은 아직 써 보지 않았습니다", "SQL은 다른 팀원이 맡았습니다", "SQL은 배울 계획입니다", "SQL을 써 본 적이 없습니다",
    "SQL 작업은 팀장이 담당", "SQL은 사용하지 못했습니다", "SQL 공부 중",
])
def test_rule_mode_ignores_not_done(text):
    assert extract._mentions(lines_of(text), "SQL") == []


@pytest.mark.parametrize("text", [
    "SQL로 월별 매출을 집계했습니다", "테스트 계획을 세우고 SQL로 결과를 확인했습니다", "중복을 놓치지 않고 SQL 제약 조건으로 막았습니다",
])
def test_rule_mode_keeps_done(text):
    assert extract._mentions(lines_of(text), "SQL")


def test_word_edges():
    assert extract._mentions(lines_of("SQLD 자격증 취득"), "SQL") == []
    assert extract._mentions(lines_of("GitHub 프로필"), "네트워크") == []


def test_tricky_experience_counts(tricky):
    r = extract.by_rule(tricky, "backend_web")
    assert r["projects"] == 1
    assert r["interns"] == 0
    assert r["certs"] == []
    assert r["awards"] == 0


def test_joined_letters_in_pdf_are_found():
    r = check(lines_of("모터 on/o\ufb00 동작을 REST API로 제어했습니다"), ("REST API", "모터 on/off 동작을 REST API로 제어했습니다"))
    assert names(r) == {"REST API"}
