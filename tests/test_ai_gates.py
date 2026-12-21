"""AI가 틀리거나 멈췄을 때 코드가 막는지. 실제 AI는 부르지 않고 흉내 낸 답을 넣는다."""
import json

import pytest
from conftest import ROOT, lines_of
from langchain_core.runnables import RunnableLambda

from server import extract, gap, search
from server.data import POOL

EXP = {"projects": 1, "interns": 0, "certs": [], "awards": 0}
LINES = lines_of("Spring Boot로 REST API 18개를 설계하고 구현했습니다")


class Fake:
    def __init__(self, answer):
        self.answer = answer

    def with_structured_output(self, *a, **k):
        return RunnableLambda(self.answer)


def report(monkeypatch, summary, action):
    words = gap.Words(summary=summary, strengths=[], gaps=[gap.Line(name="SQL", text=action)])
    monkeypatch.setattr(gap, "ai_allowed", lambda: True)
    monkeypatch.setattr(gap, "claude", lambda *a, **k: Fake(lambda _: words))
    r = gap.report(POOL["backend_web"][0], "backend_web", ["REST API", "프로그래밍 언어", "백엔드 프레임워크"], EXP, [], {})
    return r["summary"], next(g["action"] for g in r["gaps"] if g["name"] == "SQL")


def test_falls_back_when_ai_fails(monkeypatch):
    monkeypatch.setattr(extract, "ai_allowed", lambda: True)
    monkeypatch.setattr(extract, "by_ai", lambda *a: (_ for _ in ()).throw(TimeoutError()))
    r = extract.analyze(LINES, "backend_web")
    assert r["mode"] == "rule" and "REST API" in {s["name"] for s in r["skills"]}


def test_ai_invented_quote_is_dropped(monkeypatch):
    monkeypatch.setattr(extract, "ai_allowed", lambda: True)
    monkeypatch.setattr(extract, "by_ai", lambda *a: {**EXP, "found": [
        {"name": "REST API", "quote": "REST API 18개를 설계하고 구현했습니다"}, {"name": "Docker", "quote": "Docker로 배포했습니다"}]})
    r = extract.analyze(LINES, "backend_web")
    assert r["mode"] == "ai"
    assert {s["name"] for s in r["skills"]} == {"REST API"}
    assert [d["name"] for d in r["dropped"]] == ["Docker"]


def test_good_words_are_used(monkeypatch):
    s, a = report(monkeypatch, "데이터를 다룬 근거가 더 필요합니다.", "만든 서비스에 매출 집계 쿼리를 추가해 보세요.")
    assert s == "데이터를 다룬 근거가 더 필요합니다." and a == "만든 서비스에 매출 집계 쿼리를 추가해 보세요."


def test_new_numbers_are_rejected(monkeypatch):
    s, a = report(monkeypatch, "지원자 777명 중 상위권입니다.", "쿼리 9999개를 써 보세요.")
    assert "777" not in s and "9999" not in a


@pytest.mark.parametrize("phrase", json.loads((ROOT / "harness/policies/forbidden-phrases.json").read_text(encoding="utf-8"))["표현"])
def test_forbidden_phrases_are_rejected(monkeypatch, phrase):
    s, a = report(monkeypatch, f"SQL을 채우면 {phrase} 좋아집니다.", f"SQL을 채우면 {phrase} 좋아집니다.")
    assert phrase not in s and phrase not in a


def test_gap_falls_back_when_ai_fails(monkeypatch):
    monkeypatch.setattr(gap, "ai_allowed", lambda: True)
    monkeypatch.setattr(gap, "claude", lambda *a, **k: Fake(lambda _: (_ for _ in ()).throw(TimeoutError())))
    r = gap.report(POOL["backend_web"][0], "backend_web", [], EXP, [], {})
    assert r["mode"] == "rule" and r["summary"] and all(g["action"] for g in r["gaps"])


def test_job_pick_uses_ai_order(monkeypatch):
    monkeypatch.setattr(search, "ai_allowed", lambda: True)
    monkeypatch.setattr(search, "by_ai", lambda text: ["data_ai", "backend_web"])
    assert [j["id"] for j in search.jobs("추천 알고리즘 만드는 곳")] == ["data_ai", "backend_web"]


def test_unknown_job_gives_empty_list(monkeypatch):
    monkeypatch.setattr(search, "ai_allowed", lambda: True)
    monkeypatch.setattr(search, "by_ai", lambda text: [])
    assert search.jobs("소방관") == []


def test_job_pick_falls_back_to_search(monkeypatch):
    monkeypatch.setattr(search, "ai_allowed", lambda: True)
    monkeypatch.setattr(search, "by_ai", lambda text: (_ for _ in ()).throw(TimeoutError()))
    assert search.jobs("서버 개발하고 싶어요")[0]["id"] == "backend_web"
