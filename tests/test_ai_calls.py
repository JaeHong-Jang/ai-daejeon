"""Claude를 부르는 길: 오래 기다리지 않는지, 이름과 연락처를 보내지 않는지, 틀린 인용을 원문으로 바로잡는지, 횟수를 코드가 세는지."""
import time

import pytest
from conftest import lines_of
from langchain_core.runnables import RunnableLambda

from server import ai, extract, private

EMPTY = {"found": [], "projects": 0, "interns": [], "papers": [], "certs": [], "awards": 0}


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


def answer(monkeypatch, lines, **more):
    monkeypatch.setattr(extract, "claude", lambda *a, **k: Fake(lambda _: extract.Reading(**{**EMPTY, **more})))
    return extract.by_ai(lines, "backend_web")


@pytest.mark.parametrize("top", ["홍길동", "# 홍 길 동", "Gildong Hong (홍길동)", "홍길동 | 백엔드 개발자", "홍길동 010-1234-5678"])
def test_name_and_links_are_hidden(top):
    out = private.hide_all([top, "홍길동은 github.com/gildong 에 코드를 올렸습니다", "02-123-4567 · 생년월일: 2001.02.03 · 2024.03~2024.06"])
    assert not {"홍", "길", "동"} & set("".join(out)) and "gildong" not in "".join(out).lower()
    assert "123" not in out[2] and "2001" not in out[2] and "2024.03~2024.06" in out[2]


@pytest.mark.parametrize("text", ["백엔드 개발자", "Software Engineer", "정보통신 과제를 이수했습니다", "IP 주소 관리", "정확도 0.92, 요청 1200건", "이름: 정보 처리", "이름: 데이터 분석"])
def test_ordinary_text_is_not_hidden(text):
    assert private.hide_all([text]) == [text]


def test_quote_with_hidden_name_points_to_original():
    lines = lines_of("홍길동", "홍길동이 REST API를 설계했습니다")
    r = extract.check(lines, "backend_web", {**EMPTY, "found": [{"name": "REST API", "quote": "○○○이 REST API를 설계했습니다"}]})
    assert r["skills"][0]["evidence"] == [{"n": 2, "quote": "홍길동이 REST API를 설계했습니다"}]


def test_interns_are_counted_by_code(monkeypatch):
    lines = lines_of("핀테크 회사 개발팀 인턴 (2025.07~2025.08)", "Undergraduate Research Assistant, Data Lab", "학부연구생으로 참여해 일정표를 만들었습니다", "교학팀에서 1년간 근무했습니다", "같은 연구실에서 연구비를 정리했습니다")
    quotes = [x["text"] for x in lines]
    assert answer(monkeypatch, lines, interns=[*quotes, quotes[0], "이력서에 없는 인턴"])["interns"] == 2


def test_missed_intern_and_certs_are_found_by_code(monkeypatch):
    r = answer(monkeypatch, lines_of("2025.07 ~ 2025.08", "핀테크 회사 개발팀 인턴", "SQL Developer (SQLD) (K-DATA,", "Apr. 2024)"))
    assert r["interns"] == 1 and r["certs"] == ["SQLD"]
    r = answer(monkeypatch, lines_of("2025년 하반기 인턴 지원 예정", "정보처리기사 필기 시험을 준비하고 있으며 2025년에 응시할 예정"))
    assert r["interns"] == 0 and r["certs"] == []


def test_spaced_name_in_label_is_hidden():
    assert private.hide_all(["이력서", "이름: 박 서 연", "박서연은 서버를 만들었습니다"]) == ["이력서", "이름: ○ ○ ○", "○○○은 서버를 만들었습니다"]


def test_papers_are_counted_by_code(monkeypatch):
    lines = lines_of("영상 분할 모델 논문, 한국정보과학회 학술발표 (2025.06)", "제1저자로 국제 학회에 논문을 게재했습니다 (2026.02)", "현재 후속 논문을 준비 중입니다", "최신 논문을 읽고 정리했습니다")
    quotes = [x["text"] for x in lines]
    assert answer(monkeypatch, lines, papers=[quotes[0], quotes[1], quotes[1], "이력서에 없는 논문"])["papers"] == 2
    assert extract.by_rule(lines, "data_ai")["papers"] == 2
