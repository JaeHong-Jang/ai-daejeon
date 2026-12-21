"""위치, 희망 연봉, 조건으로 거르기와 맞는 회사가 없을 때의 대안."""
import pytest

BODY = {"job_id": "backend_web", "have": ["프로그래밍 언어", "REST API"], "experience": {"projects": 2, "interns": 1, "certs": [], "awards": 0}}


def ask(api, **more):
    return api.post("/api/matches", json={**BODY, **more}).json()


def test_filters_keep_only_matching(api):
    r = ask(api, gus=["서구"], min_salary=3000)
    assert 0 < r["total"] < r["pool"] and sum(r["bands"].values()) == r["total"]
    assert all(c["gu"] == "서구" and c["reach"] >= 3000 for c in r["companies"])
    r = ask(api, prefs=["balance", "growth"], must=True)
    assert r["companies"] and all(c["prefs_hit"] == 2 for c in r["companies"])


@pytest.mark.parametrize("hard", [
    {"gus": ["동구"], "min_salary": 9000}, {"min_salary": 20000}, {"gus": ["중구"], "prefs": ["balance", "growth", "stable"], "must": True},
    {"gus": ["없는구"], "min_salary": 20000, "prefs": ["mood"], "must": True}, {"gus": ["동구"], "min_salary": 4000, "prefs": ["growth"], "must": True},
])
def test_no_match_offers_ways_out(api, hard):
    r = ask(api, **hard)
    assert r["total"] < 5 and r["relax"] and r["near"]
    assert all(c["missed"] for c in r["near"])
    for way in r["relax"]:  # 알려 준 숫자가 실제로 눌렀을 때의 숫자와 같다
        assert ask(api, **{**hard, **way["patch"]})["total"] == way["count"] > r["total"]


@pytest.mark.parametrize("gus", [[], ["서구"]])
def test_boost_matches_real_change(api, gus):
    have = ["프로그래밍 언어", "백엔드 프레임워크", "REST API", "Git"]
    r = ask(api, have=have, gus=gus)
    b = r["boost"]
    good = lambda x: x["bands"]["안정"] + x["bands"]["적정"]
    assert good(r) == b["from"] and good(ask(api, have=have, gus=gus, added=[b["name"]])) == b["to"] > b["from"]
    assert r["relax"] == [] and r["near"] == []
    low = ask(api, have=[])["boost"]  # 필수 역량이 모자라도 무엇부터 채울지는 알려 준다
    assert low["name"] and low["from"] == low["to"] == 0


def test_line_tells_same_cells_apart(api):
    r = ask(api, have=["프로그래밍 언어", "SQL", "백엔드 프레임워크", "데이터베이스 설계", "REST API", "Git", "Docker", "클라우드"])
    top = [c for c in r["companies"] if c["cells"] == 10]
    assert len(top) > 5 and len({c["line"] for c in top}) > 5
    c = top[0]
    assert api.post("/api/company", json={**BODY, "id": c["id"]}).json()["cut"]["line"] == c["line"]


def test_boost_ignores_name_search(api):
    assert ask(api, q="플랜아이")["boost"] == ask(api)["boost"]


def test_any_number_of_wishes_can_be_chosen(api):
    every = ["balance", "mood", "salary", "growth", "stable"]
    for n in range(len(every) + 1):
        r = ask(api, prefs=every[:n])
        assert r["companies"] and all(len(c["prefs"]) == n for c in r["companies"])
    r = ask(api, prefs=every, must=True)
    assert all(c["prefs_hit"] == 5 for c in r["companies"]) and (r["total"] >= 5 or r["relax"])
