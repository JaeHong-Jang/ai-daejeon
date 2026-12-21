"""Claude를 부르는 한 곳. 모델, 시간당 호출 수, 기다리는 시간을 여기서 정한다."""
import os
import time
from collections import deque
from concurrent.futures import ThreadPoolExecutor
from threading import Lock

from langchain_anthropic import ChatAnthropic

MODELS = ("claude-sonnet-5-5", "claude-opus-5-5")  # 앞이 기본값. docs/모델비교_결과.json에서 정확도가 같고 두 배 빨랐다
HOURLY = int(os.getenv("AI_CALLS_PER_HOUR", "150"))
_calls, _lock = deque(), Lock()
_workers = ThreadPoolExecutor(64)


def model_name():
    return os.getenv("CLAUDE_MODEL", MODELS[0])


def ai_ready():
    return bool(os.getenv("ANTHROPIC_API_KEY"))


def ai_allowed():
    """공개 주소라 한 시간 호출 수를 막아 둔다. 넘으면 사전 방식으로 돈다."""
    now = time.time()
    with _lock:
        while _calls and now - _calls[0] > 3600:
            _calls.popleft()
        if not ai_ready() or len(_calls) >= HOURLY:
            return False
        _calls.append(now)
        return True


def claude(model=None, effort="medium", max_tokens=8000, timeout=25):
    return ChatAnthropic(model=model or model_name(), effort=effort, max_tokens=max_tokens, timeout=timeout, max_retries=3)  # 동시 호출 한도(429)에 걸리면 잠깐 쉬고 다시 묻는다


def run(chain, values, seconds):
    """다시 묻는 시간까지 합쳐 seconds초만 기다린다. 넘으면 TimeoutError."""
    return _workers.submit(chain.invoke, values).result(seconds)
