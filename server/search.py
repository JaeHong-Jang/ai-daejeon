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
WORDS = {jid: {w for d in DOCS if d.metadata["job"] == jid for w in pairs(d.page_content)} for jid in JOBS}
RETRIEVER = BM25Retriever.from_documents(DOCS, preprocess_func=pairs, k=12)

# 자료에 없는 말을 자료의 말로 잇고, 어느 직무에나 붙는 말은 뺀다
SAME = {"신약": "신약 제약 바이오", "의약": "의약 제약", "마케팅": "마케팅 경영지원 사무", "인사": "인사 경영지원 사무", "인공지능": "AI 데이터",
        "챗봇": "챗봇 LLM 자연어처리", "통계": "통계 데이터 분석", "자동화": "자동화 로봇", "교직원": "교직원 행정", "제약회사": "제약 바이오"}
FILL = re.compile(r"엔지니어|개발자|연구원|전문가|담당자?|직무|회사|하고 ?싶\S*|관련|분야|일자리|취업")


def jobs(text):
    for a, b in SAME.items():
        text = text.replace(a, b)
    text = FILL.sub(" ", text).strip() or text
    words, found = set(pairs(text)), {}
    for place, d in enumerate(RETRIEVER.invoke(text)):
        if not words & set(pairs(d.page_content)):
            continue
        hit = found.setdefault(d.metadata["job"], {"score": 0, "why": d.metadata["name"]})
        hit["score"] += 1 / (place + 5)
    for jid, hit in found.items():  # 그 직무에만 나오는 낱말일수록 앞세운다
        hit["score"] += sum(1 / sum(w in v for v in WORDS.values()) for w in words & WORDS[jid])
    best = sorted(found.items(), key=lambda x: -x[1]["score"])[:3]
    return [{"id": j, "name": JOBS[j]["이름"], "why": h["why"]} for j, h in best]
