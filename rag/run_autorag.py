"""희망 직무 찾기의 검색 설정을 AutoRAG로 고른다. 서버와 따로 도는 오프라인 비교이고, 고른 값만 server/search.py에 옮긴다.

1) 서버 환경:   python rag/run_autorag.py export    자료와 질문을 rag/build/에 꺼낸다
2) AutoRAG 환경(Python 3.11, AutoRAG 0.3.28):  python rag/run_autorag.py run 원래|낱말    자료별로 비교하고 rag/result_<자료>.json을 쓴다
"""
import json
import re
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
BUILD = HERE / "build"
QUESTIONS = [q for f in ("questions.json", "questions_ai.json") for q in json.loads((HERE / f).read_text(encoding="utf-8"))["개발"]]
TOKENIZERS = ["char2", "char23", "ko_kiwi", "space"]
TOP_K = 30
METRICS = ["retrieval_mrr", "retrieval_ndcg", "retrieval_recall"]


def grams(*sizes):
    """한글은 n글자씩, 영어와 숫자는 낱말 그대로."""
    def cut(text):
        out = []
        for w in re.findall(r"[a-z0-9+#.]+|[가-힣]+", text.lower()):
            if not re.match(r"[가-힣]", w) or len(w) < 2:
                out.append(w)
            else:
                out += [w[i:i + n] for n in sizes for i in range(len(w) - n + 1)]
        return out or [text]
    return lambda texts: [cut(t) for t in texts]


def export():
    sys.path.insert(0, str(HERE.parent))
    from server import search
    BUILD.mkdir(exist_ok=True)
    docs = [{"doc_id": f"d{i}", "contents": d.page_content, "job": d.metadata["job"]} for i, d in enumerate(search.DOCS)]
    plain = sum(len(search.requirements(j)) for j in search.JOBS.values()) + len(search.JOBS)  # 뒤는 학생이 쓰는 말
    for name, part in {"원래": docs[:plain], "낱말": docs}.items():
        (BUILD / f"corpus_{name}.json").write_text(json.dumps(part, ensure_ascii=False), encoding="utf-8")
    qa = [{"query": t, "job": j} for t, j in QUESTIONS]  # 말 다듬기를 거치지 않은 원래 질문
    (BUILD / "qa.json").write_text(json.dumps(qa, ensure_ascii=False), encoding="utf-8")
    print("문서", len(docs), "질문", len(qa))


def run(which):
    from datetime import datetime
    from importlib.metadata import version

    import pandas as pd
    import yaml
    from autorag.evaluator import Evaluator
    from autorag.nodes.lexicalretrieval import bm25

    bm25.BM25_TOKENIZER.update(char2=grams(2), char23=grams(2, 3))
    docs = json.loads((BUILD / f"corpus_{which}.json").read_text(encoding="utf-8"))
    qa = json.loads((BUILD / "qa.json").read_text(encoding="utf-8"))
    now = datetime(2026, 12, 21)
    pd.DataFrame([{"doc_id": d["doc_id"], "contents": d["contents"], "metadata": {"last_modified_datetime": now}} for d in docs]).to_parquet(BUILD / f"corpus_{which}.parquet")
    # 맞는 직무의 문서면 어느 것이든 정답이다
    pd.DataFrame([{"qid": f"q{i}", "query": q["query"], "generation_gt": [q["job"]],
                   "retrieval_gt": [[d["doc_id"] for d in docs if d["job"] == q["job"]]]} for i, q in enumerate(qa)]).to_parquet(BUILD / f"qa_{which}.parquet")
    config = {"node_lines": [{"node_line_name": "job_search", "nodes": [{
        "node_type": "lexical_retrieval", "strategy": {"metrics": METRICS}, "top_k": TOP_K,
        "modules": [{"module_type": "bm25", "bm25_tokenizer": TOKENIZERS}]}]}]}
    (BUILD / "config.yaml").write_text(yaml.safe_dump(config, allow_unicode=True), encoding="utf-8")
    shutil.rmtree(BUILD / f"project_{which}", ignore_errors=True)
    Evaluator(str(BUILD / f"qa_{which}.parquet"), str(BUILD / f"corpus_{which}.parquet"), project_dir=str(BUILD / f"project_{which}")).start_trial(str(BUILD / "config.yaml"), skip_validation=True)
    s = pd.read_csv(BUILD / f"project_{which}/0/job_search/lexical_retrieval/summary.csv")
    rows = [{"자르는 방식": eval(r["module_params"])["bm25_tokenizer"], **{m: round(float(r[m]), 4) for m in METRICS}, "AutoRAG가 고름": bool(r["is_best"])} for _, r in s.iterrows()]
    (HERE / f"result_{which}.json").write_text(json.dumps({"AutoRAG": version("AutoRAG"), "질문": len(qa), "문서": len(docs), "top_k": TOP_K, "결과": rows}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(s.to_string())


if __name__ == "__main__":
    {"export": export, "run": run}[sys.argv[1]](*sys.argv[2:])
