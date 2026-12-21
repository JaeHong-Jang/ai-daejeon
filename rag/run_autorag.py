"""희망 직무 찾기의 검색 설정을 AutoRAG로 고른다. 서버와 따로 도는 오프라인 비교이고, 고른 값만 server/search.py에 옮긴다.

1) 서버 환경:   python rag/run_autorag.py export    자료와 질문을 rag/build/에 꺼낸다
2) AutoRAG 환경(Python 3.11, AutoRAG 0.3.28):  python rag/run_autorag.py run    비교하고 rag/result.json을 쓴다
3) 서버 환경:   python rag/run_autorag.py score [개발|최종]    서버의 jobs() 첫 결과가 맞는 비율
"""
import json
import re
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
BUILD = HERE / "build"
QUESTIONS = json.loads((HERE / "questions.json").read_text(encoding="utf-8"))
TOKENIZERS = ["char2", "char23", "ko_kiwi", "space"]
TOP_K = 12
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
    (BUILD / "corpus.json").write_text(json.dumps(docs, ensure_ascii=False), encoding="utf-8")
    qa = [{"query": t, "job": j} for t, j in QUESTIONS["개발"]]  # 말 다듬기를 거치지 않은 원래 질문
    (BUILD / "qa.json").write_text(json.dumps(qa, ensure_ascii=False), encoding="utf-8")
    print("문서", len(docs), "질문", len(qa))


def run():
    from datetime import datetime
    from importlib.metadata import version

    import pandas as pd
    import yaml
    from autorag.evaluator import Evaluator
    from autorag.nodes.lexicalretrieval import bm25

    bm25.BM25_TOKENIZER.update(char2=grams(2), char23=grams(2, 3))
    docs = json.loads((BUILD / "corpus.json").read_text(encoding="utf-8"))
    qa = json.loads((BUILD / "qa.json").read_text(encoding="utf-8"))
    now = datetime(2026, 12, 21)
    pd.DataFrame([{"doc_id": d["doc_id"], "contents": d["contents"], "metadata": {"last_modified_datetime": now}} for d in docs]).to_parquet(BUILD / "corpus.parquet")
    # 맞는 직무의 문서면 어느 것이든 정답이다
    pd.DataFrame([{"qid": f"q{i}", "query": q["query"], "generation_gt": [q["job"]],
                   "retrieval_gt": [[d["doc_id"] for d in docs if d["job"] == q["job"]]]} for i, q in enumerate(qa)]).to_parquet(BUILD / "qa.parquet")
    config = {"node_lines": [{"node_line_name": "job_search", "nodes": [{
        "node_type": "lexical_retrieval", "strategy": {"metrics": METRICS}, "top_k": TOP_K,
        "modules": [{"module_type": "bm25", "bm25_tokenizer": TOKENIZERS}]}]}]}
    (BUILD / "config.yaml").write_text(yaml.safe_dump(config, allow_unicode=True), encoding="utf-8")
    shutil.rmtree(BUILD / "project", ignore_errors=True)
    Evaluator(str(BUILD / "qa.parquet"), str(BUILD / "corpus.parquet"), project_dir=str(BUILD / "project")).start_trial(str(BUILD / "config.yaml"), skip_validation=True)
    s = pd.read_csv(BUILD / "project/0/job_search/lexical_retrieval/summary.csv")
    rows = [{"자르는 방식": eval(r["module_params"])["bm25_tokenizer"], **{m: round(float(r[m]), 4) for m in METRICS}, "AutoRAG가 고름": bool(r["is_best"])} for _, r in s.iterrows()]
    (HERE / "result.json").write_text(json.dumps({"AutoRAG": version("AutoRAG"), "질문": len(qa), "문서": len(docs), "top_k": TOP_K, "결과": rows}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(s.to_string())


def score(part="개발"):
    sys.path.insert(0, str(HERE.parent))
    from server import search
    rows = [(t, j, [x["id"] for x in search.jobs(t)]) for t, j in QUESTIONS[part]]
    for t, j, got in rows:
        if got[:1] != [j]:
            print("틀림:", t, "정답", j, "결과", got)
    print(part, "첫 결과", sum(g[:1] == [j] for _, j, g in rows), "세 개 안", sum(j in g for _, j, g in rows), "전체", len(rows))


if __name__ == "__main__":
    {"export": export, "run": run, "score": score}[sys.argv[1]](*sys.argv[2:])
