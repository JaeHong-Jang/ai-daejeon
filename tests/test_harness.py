"""하네스 선언이 실제 코드와 같은지."""
import json
import re

import yaml
from conftest import ROOT

from server import extract
from server.data import JOBS, requirements

H = yaml.safe_load((ROOT / "harness/harness.yaml").read_text(encoding="utf-8"))


def test_models_match_code():
    assert H["llm"]["candidates"] == list(extract.MODELS)
    assert H["llm"]["model"] == extract.MODELS[0]


def test_agents_have_cards_and_code():
    for a in H["agents"]:
        assert (ROOT / "harness" / a["card"]).exists()
        assert (ROOT / a["code"]).exists()


def test_folders_in_contract_exist():
    root = yaml.safe_load((ROOT / "harness.yaml").read_text(encoding="utf-8"))
    for name in ("server", "web", "data", "harness", "docs", "tests", "scripts", "rag", "eval"):
        assert name in root["folders"] and (ROOT / name).is_dir()


def test_no_key_in_web_or_docs():
    for folder in ("web", "docs", "harness", "server"):
        for p in (ROOT / folder).rglob("*"):
            if p.is_file() and p.name != ".env" and "node_modules" not in p.parts and p.suffix in {".js", ".jsx", ".html", ".md", ".py", ".yaml", ".json", ".example"}:
                assert not re.search(r"sk-ant-[A-Za-z0-9]", p.read_text(encoding="utf-8", errors="ignore")), p


def test_waiting_times_match_code():
    for a in H["agents"]:
        code = (ROOT / a["code"]).read_text(encoding="utf-8")
        assert re.findall(r"\brun\(.*, (\d+)\)", code) == [str(a["total_s"])]
        made = re.search(r"claude\((.*?)\)", code)[1]
        assert (re.search(r'effort="(\w+)"', made) or [0, "medium"])[1] == a["effort"]
        assert int((re.search(r"timeout=(\d+)", made) or [0, 25])[1]) == a["timeout_s"]


def test_failure_rules_match_code():
    code = (ROOT / "server/ai.py").read_text(encoding="utf-8")
    f = H["failure"]
    assert f"max_retries={f['retries']}" in code and f'"AI_CALLS_PER_HOUR", "{f["hourly_calls"]}"' in code
    assert f"REST = {f['breaker']['rest_s']}" in code and f'_down["fails"] >= {f["breaker"]["after_failures"]}' in code
    assert (ROOT / "harness" / f["policy"]).exists() and (ROOT / f["test"]).exists()


def test_every_gate_is_declared_and_every_agent_has_a_fallback():
    used = {g for a in H["agents"] for g in a["gates"]} | {s["gate"] for steps in H["flows"].values() for s in steps if "gate" in s}
    assert used == set(H["gates"])
    assert all(a["fallback"]["by"] == "code" for a in H["agents"])


def test_claude_is_called_through_one_door():
    for p in (ROOT / "server").glob("*.py"):
        assert "ChatAnthropic" not in p.read_text(encoding="utf-8") or p.name == "ai.py"


def test_every_skill_has_a_checked_course():
    courses = json.loads((ROOT / "data/daejeon_jobs_20261221/courses.json").read_text(encoding="utf-8"))
    for job in JOBS.values():
        for r in requirements(job):
            c = courses[r["name"]]
            assert c["title"] and c["by"] and c["kind"] in {"강의", "시험", "누리집"}
            assert c["url"].startswith(("https://", "http://www.kocw.net/home/cview.do?cid="))
