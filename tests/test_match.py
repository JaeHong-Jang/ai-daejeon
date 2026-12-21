"""칸과 연봉: 채우면 내려가지 않고, 과락은 4칸을 넘지 않으며, 상한에 눌린 연봉은 범위를 만들지 않는다."""
import pytest

from server import match, salary
from server.data import COMPANIES, JOBS, POOL, requirements

FULL = {"projects": 9, "interns": 1, "certs": ["x"], "awards": 1}
NONE = {"projects": 0, "interns": 0, "certs": [], "awards": 0}


def reqs(job, group=None):
    return [r["name"] for r in requirements(JOBS[job]) if group in (None, r["group"])]


def test_companies_are_filtered():
    assert len(COMPANIES) > 2000 and all(c["members"] >= 10 for c in COMPANIES)


@pytest.mark.parametrize("job", JOBS)
def test_score_range(job):
    assert match.score(job, reqs(job), FULL)["total"] == 100
    assert match.score(job, [], NONE)["total"] == 0


@pytest.mark.parametrize("job", JOBS)
def test_adding_a_skill_never_lowers_cells(job):
    have = []
    for name in reqs(job):
        before, after = match.score(job, have, NONE), match.score(job, [*have, name], NONE)
        for c in POOL[job]:
            line, _ = match.cut(job, c)
            assert match.cells(after["total"], line, after["gate"]) >= match.cells(before["total"], line, before["gate"])
        have.append(name)


@pytest.mark.parametrize("job", JOBS)
def test_gate_caps_at_four(job):
    s = match.score(job, reqs(job, "preferred"), FULL)
    assert s["gate"]
    assert max(match.cells(s["total"], match.cut(job, c)[0], s["gate"]) for c in POOL[job]) <= 4


@pytest.mark.parametrize("job", JOBS)
def test_cut_line_range(job):
    lines = [match.cut(job, c)[0] for c in POOL[job]]
    assert 50 <= min(lines) and max(lines) <= 100


@pytest.mark.parametrize("job", JOBS)
def test_all_bands_reachable(job):
    """이력서에 따라 다섯 구간이 모두 나올 수 있어야 한다."""
    seen = set()
    names = reqs(job)
    for k in range(len(names) + 1):
        for exp in (NONE, FULL):
            seen |= {b for b, n in match.matches(job, names[:k], exp, [], "", [], "cells", "")["bands"].items() if n}
    assert seen == {"안정", "적정", "소신", "도전", "위험"}


def test_capped_salary_has_no_range():
    capped = [c for c in COMPANIES if c["capped"]]
    assert capped
    for c in capped:
        s = salary.estimate(c)
        assert s["capped"] and s["low"] is None and s["high"] is None


def test_salary_range_is_sane():
    for c in COMPANIES:
        s = salary.estimate(c)
        if s["low"] is None:
            assert s["high"] is None and (s["capped"] or s["note"])
        else:
            assert 0 < s["low"] < s["high"] <= 5001 * 1.3 * 1.12 + 10


@pytest.mark.parametrize("sort,key", [("cells", lambda c: c["cells"]), ("salary", lambda c: c["salary"]["avg"]),
                                      ("prefs", lambda c: c["prefs_hit"]), ("growth", lambda c: c["net"])])
def test_sort(sort, key):
    r = match.matches("backend_web", ["SQL", "REST API"], FULL, ["growth", "near"], "유성구", [], sort, "")
    got = [key(c) for c in r["companies"]]
    assert got == sorted(got, reverse=True)
    assert sum(r["bands"].values()) == r["total"]


def test_companies_with_wrong_industry_code_reach_the_right_job():
    bio = {c["plain"] for c in POOL["bio_pharma_research"]}
    assert {"한국생명공학연구원", "큐로셀"} <= bio and "국방과학연구소" not in bio
