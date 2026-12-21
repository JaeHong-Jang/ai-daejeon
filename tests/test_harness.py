"""하네스 선언이 실제 코드와 같은지."""
import re

import yaml
from conftest import ROOT

from server import extract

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
