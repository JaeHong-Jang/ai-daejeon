"""Claude가 끊기거나 이상한 답을 줄 때. 가짜 Claude 서버가 실제 HTTP로 고장을 내고, 세 에이전트가 모두 같은 형식으로 답하는지 본다."""
import json
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import pytest
from anthropic._base_client import BaseClient
from conftest import lines_of
from langchain_core.exceptions import OutputParserException
from langchain_core.runnables import RunnableLambda

from server import ai, extract, gap, search
from server.data import POOL

SECRET = "비밀문장"
LINES = lines_of("Spring Boot로 REST API 18개를 설계하고 구현했습니다", "GitHub에서 풀 리퀘스트 63건을 검토했습니다", SECRET)


def message(text, stop="end_turn"):
    content = [{"type": "text", "text": text}] if text else []
    return json.dumps({"id": "m", "type": "message", "role": "assistant", "model": "claude-sonnet-5-5", "content": content, "stop_reason": stop, "stop_sequence": None, "usage": {"input_tokens": 1, "output_tokens": 1}}).encode()


STATUS = {"키 틀림": 401, "잘못된 요청": 400, "호출 한도": 429, "서버 오류": 500, "과부하": 529}
BODY = {"거절": message("", "refusal"), "길이 초과로 잘림": message('{"found":[{"name":"SQL","quo', "max_tokens"), "JSON 아님": message("이력서를 볼 수 없습니다"), "HTML 응답": b"<html>login</html>", "중간에 끊김": message("{}")}


class Broken(BaseHTTPRequestHandler):
    kind, hits = "", 0

    def log_message(self, *a):
        pass

    def do_POST(self):
        Broken.hits += 1
        self.rfile.read(int(self.headers["content-length"]))
        body = BODY.get(self.kind) or json.dumps({"type": "error", "error": {"type": "api_error", "message": "x"}}).encode()
        self.send_response(STATUS.get(self.kind, 200))
        self.send_header("content-type", "application/json")
        self.send_header("content-length", str(len(body) + (500 if self.kind == "중간에 끊김" else 0)))
        self.end_headers()
        self.wfile.write(body)
        self.close_connection = True


@pytest.fixture(scope="module")
def address():
    server = ThreadingHTTPServer(("127.0.0.1", 0), Broken)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{server.server_port}"
    server.shutdown()


@pytest.mark.parametrize("kind", [*STATUS, *BODY, "연결 거부"])
def test_every_agent_answers_when_claude_is_down(monkeypatch, caplog, address, kind):
    monkeypatch.setattr(Broken, "kind", kind)
    monkeypatch.setattr(Broken, "hits", 0)
    for name in ("ANTHROPIC_BASE_URL", "ANTHROPIC_API_URL"):
        monkeypatch.setenv(name, "http://127.0.0.1:9" if kind == "연결 거부" else address)
    monkeypatch.setenv("ANTHROPIC_API_KEY", "fake")
    monkeypatch.setattr(BaseClient, "_calculate_retry_timeout", lambda *a, **k: 0)  # 다시 묻기는 하되 쉬지 않는다
    for agent in (extract, gap, search):
        monkeypatch.setattr(agent, "ai_allowed", lambda: True)

    found = extract.analyze(LINES, "backend_web")
    assert found["mode"] == "rule" and "REST API" in {s["name"] for s in found["skills"]}
    told = gap.report(POOL["backend_web"][0], "backend_web", ["REST API"], {"projects": 1, "interns": 0, "certs": [], "awards": 0}, [], {})
    assert told["mode"] == "rule" and told["summary"] and all(g["action"] for g in told["gaps"])
    assert search.jobs("서버 개발하고 싶어요")[0]["id"] == "backend_web"
    assert len(caplog.records) >= 3 and SECRET not in caplog.text  # 고장은 남기고 이력서 글은 남기지 않는다
    again = kind in ("호출 한도", "서버 오류", "과부하", "중간에 끊김")
    assert Broken.hits == (0 if kind == "연결 거부" else 12 if again else 3)  # 잠깐 막힌 것만 세 번 더 묻는다


def fail(error):
    with pytest.raises(type(error)):
        ai.run(RunnableLambda(lambda _: (_ for _ in ()).throw(error)), {}, 1)


def test_breaker_stops_calling_after_two_failures(monkeypatch):
    now = [1000.0]
    monkeypatch.setattr(ai.time, "time", lambda: now[0])
    monkeypatch.setenv("ANTHROPIC_API_KEY", "fake")
    fail(ConnectionError())
    assert ai.ai_allowed()
    fail(ConnectionError())
    assert not ai.ai_allowed()  # 쉬는 동안은 기다리지 않고 바로 사전 방식
    now[0] += ai.REST + 1
    assert ai.ai_allowed()  # 한 번 불러 보고
    fail(ConnectionError())
    assert not ai.ai_allowed()  # 또 끊기면 다시 쉰다
    now[0] += ai.REST + 1
    ai.run(RunnableLambda(lambda _: 1), {}, 1)
    fail(ConnectionError())
    assert ai.ai_allowed()  # 되살아나면 처음부터 센다


def test_unusable_answers_do_not_trip_the_breaker(monkeypatch):
    monkeypatch.setenv("ANTHROPIC_API_KEY", "fake")
    for _ in range(3):
        fail(OutputParserException("x"))
    assert ai.ai_allowed()
