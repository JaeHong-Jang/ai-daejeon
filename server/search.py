"""희망 직무 한 줄로 가까운 직무를 찾는다. LangChain BM25 검색, 한국어는 두 글자씩 잘라 비교한다."""
import re

from langchain_community.retrievers import BM25Retriever
from langchain_core.documents import Document

from .data import JOBS, VARIANTS, requirements


def pairs(text):
    out = []
    for w in re.findall(r"[a-z0-9+#.]+|[가-힣]+", text.lower()):
        out += [w] if not re.match(r"[가-힣]", w) or len(w) < 2 else [w[i:i + 2] for i in range(len(w) - 1)]
    return out


DOCS = [
    Document(page_content=" ".join([job["이름"], r["name"], *VARIANTS.get(r["name"], []), r["requirement"]]), metadata={"job": jid, "name": r["name"]})
    for jid, job in JOBS.items() for r in requirements(job)
] + [Document(page_content=" ".join([job["이름"]] * 3 + job["관련업종키워드"] + job["경험기준"]["프로젝트예시"]), metadata={"job": jid, "name": job["이름"]}) for jid, job in JOBS.items()]
RETRIEVER = BM25Retriever.from_documents(DOCS, preprocess_func=pairs, k=12)


def jobs(text):
    words, found = set(pairs(text)), {}
    for place, d in enumerate(RETRIEVER.invoke(text)):
        if not words & set(pairs(d.page_content)):
            continue
        hit = found.setdefault(d.metadata["job"], {"score": 0, "why": d.metadata["name"]})
        hit["score"] += 1 / (place + 5)
    for jid, hit in found.items():  # 직무 이름과 글자가 겹치면 앞세운다
        hit["score"] += 0.2 * len(words & set(pairs(JOBS[jid]["이름"])))
    best = sorted(found.items(), key=lambda x: -x[1]["score"])[:3]
    return [{"id": j, "name": JOBS[j]["이름"], "why": h["why"]} for j, h in best]
