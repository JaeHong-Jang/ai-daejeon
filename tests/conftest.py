"""서버를 불러오기 전에 키를 비워 AI를 부르지 않게 한다."""
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
os.environ["ANTHROPIC_API_KEY"] = ""

import pytest  # noqa: E402
from fastapi.testclient import TestClient  # noqa: E402

from server import ai, cv  # noqa: E402
from server.data import DIR  # noqa: E402
from server.main import app  # noqa: E402


@pytest.fixture(autouse=True)
def fresh_breaker():
    ai._down.update(fails=0, until=0.0)


@pytest.fixture(scope="session")
def api():
    return TestClient(app)


@pytest.fixture(scope="session")
def tricky():
    p = DIR / "model_eval" / "cv_tricky_backend.md"
    return cv.read(p.name, p.read_bytes())


def lines_of(*texts):
    return [{"n": i, "page": 1, "text": t, "kind": "p"} for i, t in enumerate(texts, 1)]
