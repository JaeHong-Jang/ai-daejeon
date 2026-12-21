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
    {"gus": ["없는구"], "min_salary": 20000, "prefs": ["mood"], "must": True},
])
def test_no_match_offers_ways_out(api, hard):
    r = ask(api, **hard)
    assert r["total"] < 5 and r["relax"] and r["near"]
    assert all(c["missed"] for c in r["near"])
    for way in r["relax"]:  # 알려 준 숫자가 실제로 눌렀을 때의 숫자와 같다
        assert ask(api, **{**hard, **way["patch"]})["total"] == way["count"] > r["total"]


def test_boost_matches_real_change(api):
    have = ["프로그래밍 언어", "백엔드 프레임워크", "REST API", "Git"]
    r = ask(api, have=have)
    b = r["boost"]
    good = lambda x: x["bands"]["안정"] + x["bands"]["적정"]
    assert good(r) == b["from"] and good(ask(api, have=have, added=[b["name"]])) == b["to"] > b["from"]
    assert r["relax"] == [] and r["near"] == []
    low = ask(api, have=[])["boost"]  # 필수 역량이 모자라도 무엇부터 채울지는 알려 준다
    assert low["name"] and low["from"] == low["to"] == 0
