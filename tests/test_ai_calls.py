"""Claude를 부르는 길: 오래 기다리지 않는지, 연락처를 보내지 않는지, 틀린 인용을 원문으로 바로잡는지."""
import time

import pytest
from conftest import lines_of
from langchain_core.runnables import RunnableLambda

from server import ai, extract

EMPTY = {"found": [], "projects": 0, "interns": 0, "certs": [], "awards": 0}


class Fake:
    def __init__(self, answer):
        self.answer = answer

    def with_structured_output(self, *a, **k):
        return RunnableLambda(self.answer)


def test_slow_ai_is_given_up():
    start = time.perf_counter()
    with pytest.raises(TimeoutError):
        ai.run(RunnableLambda(lambda _: time.sleep(1)), {}, 0.1)
    assert time.perf_counter() - start < 0.5


def test_contacts_and_extra_text_are_not_sent(monkeypatch):
    seen = []
    monkeypatch.setattr(extract, "claude", lambda *a, **k: Fake(lambda p: seen.append(p.to_string()) or extract.Reading(**EMPTY)))
    lines = lines_of("hong.gildong@example.com · +82-10-1234-5678", "010-1234-5678", "Spring Boot로 REST API 18개를 만들었습니다", "가" * 2000, *["나" * 2000] * 30)
    extract.by_ai(lines, "backend_web")
    assert "example.com" not in seen[0] and "1234" not in seen[0]
    assert "REST API 18개" in seen[0] and len(seen[0]) < extract.AI_CHARS + 5000


def test_wrong_quote_is_replaced_by_real_line():
    lines = lines_of("Tools: Git, Docker", "Kubernetes는 아직 써 보지 않았습니다")
    r = extract.check(lines, "backend_web", {**EMPTY, "found": [{"name": "Git", "quote": "Git으로 협업했습니다"}, {"name": "SQL", "quote": "SQL을 썼습니다"}]})
    assert [(s["name"], s["evidence"][0]["quote"]) for s in r["skills"]] == [("Git", "Tools: Git, Docker")]
    assert [d["name"] for d in r["dropped"]] == ["SQL"]
