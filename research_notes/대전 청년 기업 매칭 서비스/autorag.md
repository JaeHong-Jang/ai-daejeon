# AutoRAG로 검색을 고르고 백엔드에 싣는 방법

> **12월 21일 01시 추가** · 이 노트를 쓴 뒤 근거를 100건, 개발 질문을 34건으로 늘려 AutoRAG를 실제로 실행했다. ‘미실행’과 ‘실행 후 기입’으로 남은 부분, 최종 설정과 점수는 [앱 구조와 AutoRAG](../../reports/대전_AI_여행_앱_구조와_AutoRAG.md) 3장을 따른다. 아래 숫자는 근거 86건, 질문 24건 기준이다.

조사일 2026-12-21. 대상은 대전 근거 문장 86건, 개발 질문 24개, 최종 평가 질문 16개다.

표시 규칙
- **[문서]** 공식 문서·논문·저장소에서 읽음
- **[소스]** `AutoRAG-legacy` 커밋 `359544d`(2026-12-11)의 코드를 읽음. 실행하지는 않음
- **[계산]** 이 노트를 쓰며 개발 질문 24개로 직접 계산함. 최종 평가 16개의 질문과 정답은 실험에 쓰지 않음
- **[미확인]** 열지 못했거나 실행해 보지 않음

---

## 1. 결정 요약

1. **온라인 검색의 첫 경로는 장소 ID 조회다.** 대화에서 장소가 정해지면 그 장소의 근거를 전부 가져온다. 한 장소의 근거는 최대 4건이라 순위를 매길 필요가 없다. 개발 질문에서 정답 장소를 정확히 찾았다고 가정하면 24/24가 필요한 근거를 모두 얻고, 넘기는 문장은 최대 7건이다. **[계산]** 이 값은 장소 인식이 완벽할 때의 상한이다.
2. **장소가 없는 질문만 문자 2~3자 BM25로 찾는다.** "봉명동 에그파이 있는 빵집"처럼 이름이 없는 질문이다.
3. **AutoRAG는 오프라인 비교 실험에만 쓴다.** 앱 서버에는 설치하지 않는다. 고른 설정과 색인만 파일로 넘긴다.
4. **오늘 쓸 버전은 PyPI `AutoRAG==0.3.28`과 Python 3.12다.** AutoRAG 2.x는 이름만 같은 다른 제품이다.
5. **임베딩·재정렬·질문 확장은 오늘 앱에 넣지 않는다.** 여유가 있으면 비교표에 한 줄 추가하는 용도로만 돌린다.
6. **설정 차이는 이긴 문항과 진 문항을 세어 판단한다.** 24문항에서는 진 문항 없이 6문항 이상 이겨야 우연으로 보기 어렵다. 1~2문항 차이는 동률로 본다.

---

## 2. AutoRAG 자체

### 2.1 논문이 말하는 것 (arXiv 2410.20878)

출처는 모두 https://arxiv.org/abs/2410.20878 (본문 https://arxiv.org/html/2410.20878). 학회 게재 기록은 찾지 못했다. arXiv 표기는 "20 pages"뿐이다.

- **최적화 대상** · RAG를 노드(질문 확장, 검색, 문맥 보강, 재정렬, 프롬프트, 생성)로 나누고, 노드마다 후보 모듈 중 지표가 가장 좋은 것을 고른다.
- **탐색 방식** · 앞 노드의 승자를 고정하고 다음 노드로 넘어가는 탐욕 탐색이다. 앞 노드 후보가 m개, 뒤 노드 후보가 n개일 때 m×n이 아니라 m+n번 실험한다. 질문 확장처럼 직접 채점하기 어려운 노드는 뒤의 검색 노드를 고정해 놓고 간접 채점한다.
- **데이터** · ARAGOG. 논문 423편, 질문 107개, 청크 512토큰.
- **결과(Ragas Context Precision@10)**

| 단계 | 값 |
|---|---|
| 질문 확장 안 함 | 0.652 |
| 질문 분해(온도 0.2 / 1.0) | 0.604 / 0.589 |
| HyDE | 0.635 |
| BM25 | 0.649 |
| 벡터 검색(OpenAI 3-large) | 0.522 |
| RRF k=3 / 5 / 10 | 0.640 / 0.668 / 0.676 |
| CC 0.7:0.3 | 0.653 |
| DBSF 0.7:0.3 | 0.696 (최고) |

  재정렬(@5)은 생략 0.771, Flag Embedding Reranker 0.830, Flag LLM Reranker 0.838이다. 작은 Sentence Transformer 재정렬기는 0.732로 **생략보다 나빴다.**
- **논문이 밝힌 한계** · 하이브리드 가중치 탐색 범위가 좁음, Ragas 지표 비용이 커 재현이 어려움, **AutoRAG가 파이프라인을 실제로 얼마나 개선하는지 잰 메타 평가가 없음**, LLM 출력 변동.

**우리에게 주는 뜻** · 질문 확장과 재정렬은 "넣으면 좋아지는 것"이 아니다. 생략하는 후보(`pass_*`)를 항상 함께 넣는다.

### 2.2 버전 상태

| 항목 | 확인한 내용 | 출처 |
|---|---|---|
| PyPI 최신 | `0.3.28`, 2026-12-11 업로드 | https://pypi.org/pypi/AutoRAG/json |
| Python | `>=3.10,<3.13`. **3.13·3.14에는 설치할 수 없음** | 같은 곳 |
| PyPI가 가리키는 저장소 | `Marker-Inc-Korea/AutoRAG-legacy` | 같은 곳 |
| legacy의 위치 | 버그 수정·의존성 갱신·PyPI 배포를 계속함. 새 기능은 2.0에서 개발 | https://github.com/Marker-Inc-Korea/AutoRAG-legacy |
| 2.x의 정체 | `v2.18.1`(2026-12-20). npm 패키지 `@autorag/librarian`. Node 24 이상 또는 Bun 1.2 이상. 로컬 파일·메일·채팅을 찾는 에이전트 도구 | https://github.com/Marker-Inc-Korea/AutoRAG |

2.x README에는 노드별 최적화 YAML이 없고 v1은 "Legacy v1"로 따로 연결돼 있다. 모듈을 비교해 최적 설정을 뽑는 목적에는 **0.3.28**을 쓴다.

### 2.3 무엇이 필요하고 무엇이 필요 없나

| 조건 | 자바 | OpenAI 키 | 벡터 DB | 추가 설치 |
|---|---|---|---|---|
| BM25 `space` | 불필요 | 불필요 | 불필요 | 기본 패키지 |
| BM25 `ko_kiwi` | 불필요 | 불필요 | 불필요 | `AutoRAG[ko]` 또는 `kiwipiepy` |
| BM25 `ko_okt`, `ko_kkma` | **JDK 17 필요** | 불필요 | 불필요 | `AutoRAG[ko]`(konlpy) |
| 의미 검색 `vectordb: default` | 불필요 | **필요** | Chroma가 로컬 파일로 자동 생성 | 기본 패키지 |
| 의미 검색, 로컬 모델 | 불필요 | 불필요 | Chroma 로컬 파일 | `AutoRAG[gpu]` |
| 로컬 재정렬 | 불필요 | 불필요 | 불필요 | `AutoRAG[gpu]` |

근거: JDK 17은 https://marker-inc-korea.github.io/AutoRAG/install.html. 기본 벡터 DB가 OpenAI 임베딩을 쓰는 것은 `autorag/vectordb/__init__.py` **[소스]**. Chroma는 별도 서버 없이 `client_type: persistent`로 동작한다(https://marker-inc-korea.github.io/AutoRAG/integration/vectordb/chroma.html). `[all]`에는 `vllm`과 `unstructured`까지 들어가므로 쓰지 않는다(PyPI 메타데이터).

### 2.4 지표와 선택 전략

- 검색 지표는 `retrieval_recall`, `retrieval_precision`, `retrieval_f1`, `retrieval_ndcg`, `retrieval_mrr`, `retrieval_map` 여섯 개다. **[소스]** `autorag/evaluation/metric/retrieval.py`
- 전략은 `mean`(기본), `rank`(지표별 순위의 역수 합), `normalize_mean`이다. https://marker-inc-korea.github.io/AutoRAG/optimization/strategies.html
- `speed_threshold`는 질문당 평균 실행 초다. 넘는 모듈을 먼저 탈락시킨 뒤 점수를 비교한다. 전부 넘으면 아무것도 탈락시키지 않는다. **[소스]** `autorag/strategy.py`
- **동점이면 YAML에서 먼저 적은 후보가 이긴다.** 지연이나 비용으로 동점을 가르지 않는다. **[소스]** `select_best_average`는 최댓값의 첫 위치를 고른다.

**우리 지표와 연결하기** · `retrieval_gt`의 바깥 목록은 "모두 필요", 안쪽 목록은 "하나면 됨"으로 계산된다. 따라서 문항별 `retrieval_recall == 1.0`인 비율이 우리가 쓰는 "필요한 근거를 모두 찾은 비율"과 같다. 요약표의 평균 recall은 다른 값이다. 근거 2건 중 1건만 찾아도 0.5가 더해지기 때문이다. 문항별 값은 노드 폴더의 `0.parquet`, `1.parquet`에 저장된다. **[소스]**

### 2.5 소스를 읽고 찾은 함정

| 함정 | 결과 | 대응 |
|---|---|---|
| 지표는 그 노드의 `top_k` 전체로 계산됨 | `top_k: 10`으로 돌리면 recall@5가 아니라 recall@10이 나옴 | 토크나이저 비교는 `top_k: 5`로 별도 실행 |
| 하이브리드는 앞 노드가 넘긴 후보 안에서만 합침 | 앞 노드가 5건이면 합칠 재료가 부족 | 하이브리드 실행에서는 앞 노드 `top_k: 20`, 하이브리드 `top_k: 5` |
| 하이브리드 노드에는 "합치지 않음" 후보가 없음 | BM25 단독이 더 좋아도 최적 설정에 의미 검색이 포함됨 | 어휘·의미·하이브리드 `summary.csv`를 사람이 나란히 비교 |
| `hybrid_rrf` 기본값은 k=4~80의 77개, `hybrid_cc`는 가중치 101개를 시험 | 질문 24개로 178개 조합을 고르게 됨 | RRF는 `(60,60)`으로 고정, CC는 11단계 이하 |
| 의미·어휘 노드 없이 하이브리드만 두면 assert로 중단 | 실행 실패 | 세 노드를 모두 적음 |
| BM25 다음에 바로 재정렬기를 두면 `retrieved_contents` 열을 지우다 실패할 것으로 보임 | `KeyError` 예상. **[미확인]** 실행 안 함 | 재정렬은 하이브리드 뒤에만 배치 |
| 프로젝트 폴더에 `corpus.parquet`이 있으면 새 파일로 덮지 않고, BM25 색인은 새 `doc_id`만 추가 | **같은 ID의 문장을 고치면 옛 문장으로 검색됨** | 자료나 질문이 바뀌면 새 프로젝트 폴더. 공식 문제 해결 문서도 데이터마다 폴더를 나누라고 안내 |
| `ko_kiwi`는 질문마다 `Kiwi()`를 새로 만듦 | 실험 시간과 AutoRAG `Runner`의 응답 지연이 늘어남 | 앱에서는 Kiwi 객체를 한 번만 생성 |
| `space`는 ASCII 문장부호만 지우고 `·`는 남김. BM25 식도 우리와 다름(Okapi IDF) | 우리 기준값과 소수점 차이가 날 수 있음 | 같은 방식을 흉내 내 계산하니 상위 5개는 똑같이 16/24 **[계산]** |
| 문자 2~3자 토크나이저는 AutoRAG에 없음 | 현재 1등 후보가 AutoRAG 비교표에 들어가지 않음 | 직접 계산한 행으로 나란히 표시. 같은 문항·같은 지표로 채점 |

공식 안내: https://marker-inc-korea.github.io/AutoRAG/troubleshooting.html

### 2.6 YAML 골격

문서의 [한국어 예제](https://github.com/Marker-Inc-Korea/AutoRAG-legacy/blob/main/sample_config/rag/korean/non_gpu/compact_korean.yaml)와 노드·모듈 이름, 인자를 대조했다. 실행은 하지 않았다.

**실험 A · 토크나이저 비교. 키·자바·모델 다운로드가 필요 없음**

```yaml
node_lines:
  - node_line_name: retrieve_node_line
    nodes:
      - node_type: lexical_retrieval
        strategy:
          metrics: [retrieval_recall, retrieval_ndcg, retrieval_mrr]
          strategy: mean
          speed_threshold: 10
        top_k: 5
        modules:
          - module_type: bm25
            bm25_tokenizer: [space, ko_kiwi]   # 동점이면 앞이 이김. JDK 17이 있으면 ko_okt 추가
```

**실험 B · 의미 검색과 결합. 시간이 남을 때만**

```yaml
vectordb:
  - name: kure_v1
    db_type: chroma
    client_type: persistent
    embedding_model:
      - type: huggingface              # AutoRAG[gpu] 필요
        model_name: nlpai-lab/KURE-v1
    collection_name: daejeon_20261219_kure_v1
    path: ${PROJECT_DIR}/resources/chroma
  # API로 바꿀 때: type: openai, model_name: text-embedding-3-small

node_lines:
  - node_line_name: retrieve_node_line
    nodes:
      - node_type: lexical_retrieval
        strategy: {metrics: [retrieval_recall, retrieval_ndcg]}
        top_k: 20
        modules:
          - module_type: bm25
            bm25_tokenizer: ko_kiwi    # 실험 A의 승자로 고정
      - node_type: semantic_retrieval
        strategy: {metrics: [retrieval_recall, retrieval_ndcg]}
        top_k: 20
        modules:
          - module_type: vectordb
            vectordb: kure_v1
      - node_type: hybrid_retrieval
        strategy: {metrics: [retrieval_recall, retrieval_ndcg]}
        top_k: 5
        modules:
          - module_type: hybrid_rrf
            weight_range: (60,60)      # k=60 하나만
          - module_type: hybrid_cc
            normalize_method: tmm
            weight_range: (0.0,1.0)    # 1.0이면 의미 검색만, 0.0이면 어휘 검색만
            test_weight_size: 11
      # 재정렬까지 볼 때만
      - node_type: passage_reranker
        strategy: {metrics: [retrieval_recall, retrieval_ndcg], speed_threshold: 2}
        top_k: 3                       # 5건을 5건으로 재정렬하면 recall이 변하지 않음
        modules:
          - module_type: pass_reranker # 생략 후보
          - module_type: sentence_transformer_reranker
            model_name: dragonkue/bge-reranker-v2-m3-ko
```

재정렬 효과를 recall@5로 보려면 하이브리드 `top_k`를 10~20, 재정렬 `top_k`를 5로 바꾼 별도 실행이 필요하다.

### 2.7 실행 순서

```bash
autorag validate --config exp_a.yaml --qa_data_path qa.parquet --corpus_data_path corpus.parquet
autorag evaluate --config exp_a.yaml --qa_data_path qa.parquet --corpus_data_path corpus.parquet --project_dir ~/rag_runs/20261219_a
autorag extract_best_config --trial_path ~/rag_runs/20261219_a/0 --output_path best_a.yaml
autorag dashboard --trial_dir ~/rag_runs/20261219_a/0 --port 7690
```

출처: https://github.com/Marker-Inc-Korea/AutoRAG-legacy/blob/main/docs/source/tutorial.md , `autorag/cli.py` **[소스]**

- `evaluate`는 검증을 먼저 자동 실행한다. `--skip_validation true`로 끈다.
- 실패한 실행은 `autorag restart_evaluate --trial_path …`로 이어간다.
- Python에서는 `Evaluator(qa_data_path, corpus_data_path, project_dir).start_trial("exp_a.yaml")`, `extract_best_config(trial_path, output_path)`를 쓴다.
- 최종 평가는 추출한 설정과 `qa_holdout.parquet`을 **새 프로젝트 폴더**에서 한 번 실행한다.

### 2.8 서비스로 띄우는 공식 방법과 그대로 쓰지 않는 이유

| 방법 | 호출 | 주의 |
|---|---|---|
| API 서버 | `autorag run_api --trial_dir … --port 8000` 후 `POST /v1/retrieve {"query": …}` | FastAPI가 아니라 Quart 앱. 별도 프로세스가 됨. 문서는 https://marker-inc-korea.github.io/AutoRAG/deploy/api_endpoint.html |
| 앱 안의 `Runner` | `Runner.from_trial_folder(trial).run(q, result_column="retrieved_ids")` | 기본 `result_column`이 `generated_texts`라 검색만 있는 설정에서는 반드시 바꿔야 함. BM25 단독이면 열 이름이 `retrieved_ids_lexical` |

`Runner`를 FastAPI의 `async def` 안에서 부르면, BM25가 실행 중인 이벤트 루프에 `run_until_complete`를 호출하므로 실패한다. 일반 `def` 엔드포인트에 두거나 `nest_asyncio`를 적용해야 한다. **[소스]** 공식 문제 해결 문서도 API 서버에서 `nest_asyncio.apply()`를 안내한다. 그런데 `nest_asyncio`는 표준 루프가 아니면 패치를 거부한다(https://github.com/erdewit/nest_asyncio/blob/master/nest_asyncio.py). uvicorn이 uvloop를 쓰면 충돌할 수 있다.

앱이 Python 3.14이면 AutoRAG를 같은 환경에 설치할 수도 없다. **결론은 두 환경을 분리하고 파일로만 연결하는 것이다.**

---

## 3. 논문이 바꾸는 결정

| # | 논문 | 게재 | 잰 것과 핵심 숫자 | 우리 결정 | URL |
|---|---|---|---|---|---|
| 1 | AutoRAG | arXiv 2024 | 질문 107개. 질문 분해 0.604 < 생략 0.652. BM25 0.649 > 벡터 0.522 | 생략 후보를 항상 포함. BM25부터 | https://arxiv.org/abs/2410.20878 |
| 2 | An Analysis of Hyper-Parameter Optimization Methods for RAG | AAAI 2026 워크숍 | 5개 데이터, 162개 조합 전체 탐색. **약 10개 조합만 봐도 전체 탐색과 비슷.** 무작위 탐색도 잘 작동. 파이프라인 순서대로 하는 탐욕 탐색은 더 느리게 수렴 | 조합을 10개 이하로 제한. 순서는 "모델·토크나이저 먼저" | https://arxiv.org/abs/2505.03452 |
| 3 | AutoRAG-HP | Findings of EMNLP 2024 | 온라인 밴딧 탐색. 전체 탐색 대비 LLM 호출 약 20%로 Recall@5 약 0.8 | 이용자 피드백과 호출량이 있을 때의 방법. 오늘은 쓰지 않음 | https://aclanthology.org/2024.findings-emnlp.223/ |
| 4 | Searching for Best Practices in RAG | EMNLP 2024 | Hybrid 1.45초, Hybrid+HyDE 11.71초. RAG 점수 0.498과 0.580. 논문은 실제로 쓸 때 HyDE 없는 방식을 권함 | HyDE 제외. 재정렬은 별도 실험으로 | https://aclanthology.org/2024.emnlp-main.981/ |
| 5 | An Analysis of Fusion Functions for Hybrid Retrieval | ACM TOIS 2023 | CC가 RRF보다 NDCG가 높고, RRF는 k에 민감하며 조정한 값이 다른 데이터로 잘 옮겨가지 않음. CC는 적은 질문으로 가중치를 맞춤 | RRF k를 24문항으로 조정하지 않음. 합친다면 CC `tmm`을 11단계로 | https://arxiv.org/abs/2210.11934 |
| 6 | Question Decomposition for RAG | ACL 2025 학생 워크숍 | MultiHop-RAG Hits@10 0.781→분해 0.810→분해+재정렬 0.872. 분해 비용은 질문당 16.7초 | 별도 LLM 분해 호출을 만들지 않음. 조건 추출 때 장소 목록을 함께 받음 | https://aclanthology.org/2025.acl-srw.32/ |
| 7 | Better Than Whitespace | arXiv 2022 | Mr. TyDi 한국어 BM25. 띄어쓰기 MRR@100 0.221, 한국어 분석기 0.285, mBERT 0.169. Recall@100 0.396, 0.619, 0.367 | 띄어쓰기는 기준선으로만. 범용 서브워드 토크나이저 제외 | https://arxiv.org/abs/2210.05481 |
| 8 | CJK 실험 (Tomlinson) | NTCIR-5, 2005 | 한국어 제목 질의 50개. 문자 n-gram과 형태소 기반의 MAP 차이 +0.021, 95% 구간 −0.02~0.06. 유의하지 않음 | 문자 n-gram을 임시방편이 아닌 정식 후보로 둠 | https://aclanthology.org/www.mt-archive.info/NTCIR-2005-Tomlinson.pdf |
| 9 | The Effect of Topic Set Size on Retrieval Experiment Error | SIGIR 2002 | 질문 25개 이하에서 오류율을 직접 계산. 예상보다 커 질문이 적을 때 주의하라고 결론. **초록만 확인** | 평균 점수 차이 대신 문항별 승패와 정확 검정 | https://nist.gov/publications/effect-topic-set-size-retrieval-experiment-error |
| 10 | On Over-fitting in Model Selection | JMLR 2010 | 선택 기준의 분산이 크면 설정을 고르는 과정에서도 과적합이 생김. **초록만 확인** | 후보 수를 먼저 정하고 최종 평가는 한 번 | https://www.jmlr.org/papers/v11/cawley10a.html |

보조 자료(논문 아님)
- **AutoRAG 한국어 토크나이저 비교** · BM25 recall@5가 `ko_okt` 0.9649, `ko_kkma` 0.9649, `ko_kiwi` 0.9474, `space` 0.8509. https://github.com/Marker-Inc-Korea/AutoRAG-example-tokenizer-benchmark
- **AutoRAG 한국어 임베딩 비교** · recall@5가 bge-m3 0.9298, Upstage 0.8947, OpenAI 3-large 0.8421, 3-small 0.8070. https://github.com/Marker-Inc-Korea/AutoRAG-example-korean-embedding-benchmark 두 비교의 데이터가 완전히 같은지는 README만으로 확정하지 못했다.
- **한국어 합성명사 이슈 #1952** · 9만 2천 건 말뭉치에서 합성명사 질의 hit@5가 형태소만 0.515, 문자 2-gram 0.685, 형태소+합성명사 0.705. https://github.com/Marker-Inc-Korea/AutoRAG/issues/1952 작성자의 자체 측정이다.

**종합** · 짧은 한국어 문장과 고유명사 중심 질문에서는 어휘 검색을 먼저 다듬는 편이 근거가 많다. 임베딩을 더한다고 좋아진다는 보장은 이 자료들에 없다.

---

## 4. 질문 24개로 무엇을 말할 수 있나

한 문항은 4.2%p다. 아래는 정확 이항 계산이다. **[계산]**

| 결과 | 비율 | 95% 구간(Wilson) |
|---|---:|---:|
| 16/24 | 66.7% | 46.7~82.0% |
| 23/24 | 95.8% | 79.8~99.3% |
| 24/24 | 100% | 86.2~100% |
| 16/16 (최종) | 100% | 80.6~100% |

같은 질문에 대한 두 방식의 승패를 McNemar 정확 검정(양측)으로 본 값이다.

| 이김-짐 | p |
|---|---:|
| 1-0 | 1.00 |
| 3-0 | 0.25 |
| 5-0 | 0.063 |
| **6-0** | **0.031** |
| 7-1 | 0.070 |
| **8-1** | **0.039** |

**우리 자료에 적용하면**
- 문자 2~3자 대 띄어쓰기는 **7승 0패, p=0.016**이다. 이 차이는 말할 수 있다.
- 23/24와 24/24의 차이는 1승이라 p=1.00이다. 순위를 주장할 수 없다.
- 실제로 **문자 2자만 쓰면 24/24**가 나온다. 23/24보다 낫다는 근거가 아니라 문항이 적다는 신호다.

**후보를 많이 시험하면 만점이 저절로 나온다** · 실력이 모두 90%로 같은 독립 후보 10개를 시험하면 그중 하나가 24/24를 받을 확률이 56.5%, 50개면 98.4%다. **[계산]** 실제 후보들은 서로 비슷하므로 확률은 이보다 낮지만 방향은 같다. AutoRAG 기본값의 178개 하이브리드 조합을 그대로 쓰지 않는 이유다.

### 선택 규칙

1. 후보 목록을 실행 전에 적는다. 10개를 넘기지 않는다.
2. 1차 지표는 "필요한 근거를 모두 상위 5개에서 찾음"이다.
3. 기준 방식과 문항별로 짝지어 이김·짐을 센다. 진 문항이 없고 6문항 이상 이기면 교체한다. 그 외에는 동률이다.
4. 동률이면 이 순서로 고른다.
   1. 금지·마감·휴무 근거를 놓친 문항이 적은 쪽
   2. 외부 API와 모델이 필요 없는 쪽
   3. p95 지연이 짧은 쪽
   4. 설정이 단순한 쪽
5. 고른 설정을 고정하고 최종 평가 16문항을 **한 번만** 실행한다. 결과가 나빠도 설정을 바꾸지 않고 그대로 보고한다.
6. 발표에는 "24문항 중 23문항"처럼 개수로 적는다. "정확도 95.8%"라고 쓰지 않는다.

질문은 같은 자료를 보고 만든 것이라 실제 이용자 질문보다 쉬울 수 있다. 위 구간은 이 편향을 포함하지 않는다.

---

## 5. Q11은 왜 놓쳤고 무엇으로 해결되나

"성심당 케이크를 트래블라운지와 은행점 중 어디에 냉장으로 맡길까?" **[계산]**

| 방법 | `CENTER_COLD` 순위 |
|---|---:|
| 원래 질문, 문자 2~3자 | 10위 |
| 장소별로 문장만 나눔: "성심당 케이크를 은행점에 냉장으로 맡길까?" | 7위. **여전히 실패** |
| 장소와 확인할 조건만 남김: "은행점 냉장 보관" | **1위** |
| 장소 ID `L02`로 바로 조회 | 순위 불필요 |

단순한 질문 분해로는 부족하다. 정답 문장에 "케이크", "성심당", "맡길까"가 없어서 이 단어들이 다른 문장을 위로 올린다. LLM이 조건을 추출할 때 이미 `장소 목록`과 `확인할 조건`을 뽑으므로, 그 값을 검색 입력으로 쓰면 추가 호출 없이 해결된다.

AutoRAG의 `query_decompose`는 하위 질문마다 자리를 균등하게 나눠 준다(`evenly_distribute_passages`, **[소스]**). 자리 배분 자체는 우리 생각과 같지만 LLM 호출이 추가되고 기본 프롬프트가 영어다.

---

## 6. 한국어 임베딩과 재정렬 모델

### 6.1 임베딩

KURE-v2 카드의 MTEB(kor, v2) 9개 과제 평균 nDCG@10이다. https://huggingface.co/nlpai-lab/KURE-v2

| 모델 | 매개변수 | 라이선스 | 평균 | 쓰는 데 걸리는 점 |
|---|---:|---|---:|---|
| nlpai-lab/KURE-v2 | 약 1.5억 | Apache-2.0 | **0.8160** | 토큰마다 벡터를 만드는 방식. AutoRAG의 `vectordb` 모듈에 바로 넣을 수 없음 |
| Qwen/Qwen3-Embedding-4B | 40억 | Apache-2.0 | 0.7737 | CPU에는 큼 |
| **nlpai-lab/KURE-v1** | 5.7억 | MIT | **0.7616** | AutoRAG에 바로 연결 가능 |
| dragonkue/BGE-m3-ko | 5.7억 | Apache-2.0 | 0.7547 | 바로 연결 가능 |
| BAAI/bge-m3 | 5.7억 | MIT | 0.7509 | AutoRAG 내장 이름 `huggingface_bge_m3` |
| dragonkue/multilingual-e5-small-ko | 1.2억 | Apache-2.0 | 해당 표에 없음 | `query:`/`passage:` 접두어 필요. 자체 카드의 7개 과제 평균 0.689, 같은 표의 bge-m3 0.724 |

매개변수와 라이선스는 Hugging Face API의 모델 정보로 확인했다.

API
- **OpenAI `text-embedding-3-small`** · 100만 토큰당 $0.02, 3-large는 $0.13. https://developers.openai.com/api/docs/pricing AutoRAG가 이름으로 지원한다.
- **Upstage `solar-embedding-2-query` / `solar-embedding-2-passage`** · 1,024차원, 분당 100회. https://console.upstage.ai/docs/capabilities/embed 요금표는 Embed 2를 100만 토큰당 0.02로 적었다. https://www.upstage.ai/pricing
- **주의** · Upstage의 `embedding-query`, `embedding-passage`는 아직 1세대를 가리키며 **2026-12-31(UTC)에 종료**된다. 예제 코드를 복사할 때 전체 이름을 쓴다.
- 카카오가 10월 29일 Kanana-2 임베딩 1.3B·3B를 공개했다는 기사는 검색 결과로만 봤다. 점수는 찾지 못했다. **[미확인]**

**추천 · `nlpai-lab/KURE-v1`을 오프라인 비교용으로만.** API 키 없이 돌고 라이선스가 단순하며 AutoRAG에 그대로 들어간다. 가중치가 커서(5.7억 개) 행사 전에 내려받아야 한다. 서비스에 의미 검색이 필요해지면 그때 API와 다시 비교한다.

### 6.2 재정렬

| 모델 | 매개변수 | 라이선스 | 한국어 결과 |
|---|---:|---|---|
| **dragonkue/bge-reranker-v2-m3-ko** | 5.7억 | Apache-2.0 | top-1 F1 **0.9123** |
| BAAI/bge-reranker-v2-m3 | 5.7억 | Apache-2.0 | 0.8772 |
| Dongjin-kr/ko-reranker | 5.6억 | MIT | 0.8509 |

수치는 https://huggingface.co/dragonkue/bge-reranker-v2-m3-ko 카드의 자체 측정이다. 만든 사람이 잰 값이므로 독립 검증은 아니다. Cohere는 재정렬을 "질문 1개+문서 최대 100개"를 한 단위로 과금하지만 공식 요금 페이지에서 금액을 확인하지 못했다(https://cohere.com/pricing).

**추천 · 쓴다면 `dragonkue/bge-reranker-v2-m3-ko`. 오늘 앱에는 넣지 않는다.** 한 장소의 근거가 최대 4건이라 순서를 바꿔 얻을 것이 거의 없다.

### 6.3 CPU 지연

위 모델들의 공개된 CPU 지연 수치는 찾지 못했다. KURE-v2 카드의 질문 인코딩 13.8ms는 A100 GPU 값이다. 비교로, 문자 2~3자 BM25는 순수 Python으로 이 PC에서 질문당 약 0.2ms였다. **[계산]**

---

## 7. 백엔드 설계

### 7.1 전체 구조

```
[오프라인 · Python 3.12 · AutoRAG]           [온라인 · FastAPI]
corpus + qa(개발)                             시작할 때 bundle 1개를 메모리에 올림
  → 실험 A/B 실행                                 ↓
  → 문항별 결과 + 직접 계산한 BM25          대화 → LLM 조건 추출(장소, 조건, 날짜)
  → 선택 규칙 적용                                ↓
  → bundle 폴더로 내보냄  ──── 파일만 ────▶  ① 장소 ID가 있으면 그 장소 근거 전부
                                              ② 없으면 문자 2~3자 BM25 상위 5건
                                              ③ 둘 다 없으면 "확인 필요"
                                                  ↓
                                              시간 계산(코드) + 근거 문장 표시
```

### 7.2 묶음(bundle)에 넣을 것

`bundle_id`는 자료와 설정 파일의 SHA-256 앞자리로 만든다.

| 파일 | 내용 |
|---|---|
| `manifest.json` | `bundle_id`, 자료 해시, 질문 파일 해시, 생성 시각, AutoRAG·kiwipiepy 버전, 임베딩 모델명 |
| `retriever.json` | 방식, 토큰 단위, k1, b, top_k |
| `corpus.json` | 문장과 `doc_id`, `place_id`, `kind`, `status`, 출처 URL |
| `eval.csv` | 후보×문항별 성공 여부, 상위 5개 ID, 지연 |
| `smoke.json` | 질문 5개와 기대 문서 ID |

- 86건의 BM25 색인은 시작할 때 다시 만들면 된다. 색인 파일을 저장하지 않으면 자료와 색인이 어긋날 일도 없다.
- 서버가 시작되면 `smoke.json`을 돌린다. 기대 ID와 다르면 직전 묶음으로 되돌린다.
- `GET /health`가 `bundle_id`를 돌려주면 평가한 설정과 서비스 중인 설정이 같은지 바로 확인할 수 있다.

### 7.3 장애 대비

| 상황 | 동작 |
|---|---|
| 임베딩 API 실패 | 기본 경로가 API를 쓰지 않으므로 영향 없음. 나중에 의미 검색을 켜면 제한 시간 1초, 재시도 없이 BM25 결과만 사용하고 `degraded=true` 기록 |
| LLM 조건 추출 실패 | 입력 문장에서 장소 별칭을 문자열로 찾아 ①을 시도. 없으면 ② |
| 근거 없음 | 가능하다고 말하지 않고 "확인 필요" |
| 비교 대상 중 한 곳만 근거가 있음 | 근거가 없는 쪽을 "확인 필요"로 표시. 남은 쪽을 정답으로 단정하지 않음 |
| `announced`·`needs_review` 자료 | 상태를 화면에 함께 표시 |

### 7.4 두 시간 동안 막히지 않게 돌리는 법

1. **앱은 처음부터 직접 만든 BM25로 시작한다.** AutoRAG 결과를 기다리는 작업이 없어야 한다.
2. AutoRAG는 **별도 uv 환경의 별도 프로세스**로 실행하고 로그를 파일로 남긴다. FastAPI의 `BackgroundTasks`에 넣지 않는다. 서버 재시작과 함께 죽고, 버전도 맞지 않는다.
3. 실행 순서는 실험 A가 먼저다. A가 끝나면 비교표가 이미 성립한다. B는 선택이다.
4. **중단선** · 15시 50분까지 A가 나오지 않으면 AutoRAG를 접는다. 직접 계산한 비교표로 발표하고 "AutoRAG 실행은 실패"라고 적는다.
5. 새 설정은 선택 규칙을 통과할 때만 묶음으로 내보낸다. 16시 20분 이후에는 바꾸지 않는다.
6. 프로젝트 폴더는 `/mnt/c`의 한글 경로가 아니라 WSL 홈의 영문 경로에 둔다.

행사 규칙상 15시 이전에 시제품 코드를 쓸 수 없다. YAML 작성과 실험 실행이 여기에 포함되는지는 주최 측 안내로 확인해야 한다. **[미확인]**

### 7.5 남길 로그

요청마다 `request_id`, `bundle_id`, 경로(`place`/`bm25`/`none`), 추출한 장소 ID와 조건, 검색 문자열, 돌려준 `doc_id`와 점수, 단계별 지연(ms), LLM 토큰 수, `degraded`, 최종 판정을 JSON 한 줄로 남긴다. 대화 원문은 개인정보가 섞일 수 있으므로 저장하지 않는다.

### 7.6 심사위원에게 보여 줄 표

화면 하나에 표 하나만 둔다. 개발 24문항, 상위 5개 기준이다.

| 방식 | 모든 근거를 찾은 질문 | 기준 대비 이김-짐 | 질문당 지연 | 외부 비용 |
|---|---:|---:|---:|---:|
| 띄어쓰기 BM25 (기준) | 16/24 | – | 실측 | 0원 |
| AutoRAG `ko_kiwi` | 실행 후 기입 | 실행 후 | 실측 | 0원 |
| 문자 2~3자 BM25 | 23/24 | 7-0 | 약 0.2ms | 0원 |
| 장소 ID + 문자 2~3자 | 실행 후 기입 | 실행 후 | 실측 | 0원 |
| (선택) KURE-v1 결합 | 실행 후 기입 | 실행 후 | 실측 | 0원 |

표 아래에 Q11 한 문항의 전후를 붙인다. "은행점 냉장 근거가 10위라 놓쳤다 → 장소로 찾으니 바로 나왔다"가 숫자보다 잘 전달된다. 최종 16문항 결과는 별도 줄에 한 번 실행했다고 밝혀 적는다.

### 7.7 무거운 모듈이 값을 하나

| 모듈 | 86건에서의 판단 |
|---|---|
| 벡터 DB 서버 | 불필요. 의미 검색을 해도 86개 벡터는 배열로 충분 |
| 하이브리드 결합 | 오늘은 불필요. 남은 실패가 1건이고 그 원인은 결합 방식이 아님 |
| 재정렬 | 불필요. 한 장소에 최대 4건 |
| HyDE·다중 질문 생성 | 불필요. LLM 호출과 지연만 늘어남 |
| 문맥 보강(앞뒤 문장) | 부적합. 문장마다 독립된 사실이라 이웃 문장이 다른 가게일 수 있음 |
| 문맥 압축 | 불필요. 문장이 31~106자 |
| BM25 토크나이저 비교 | **값을 함.** 띄어쓰기 대비 7문항 차이 |
| 문항별 평가 기록 | **값을 함.** 자료를 고칠 때마다 회귀를 잡음 |

**가장 단순하고 튼튼한 구성 · 장소 ID 조회 + 문자 2~3자 BM25 + "확인 필요".** AutoRAG의 쓸모는 이 선택이 짐작이 아니라 비교 결과임을 보여 주는 데 있다. 자료가 수천 건으로 늘거나 실제 질문에 동의어·오타가 많아지면 의미 검색을 다시 검토한다.

---

## 8. 설치와 실행에서 알려진 문제

| 문제 | 상태 | 대응 | 출처 |
|---|---|---|---|
| Python 3.13·3.14 미지원 | 현재 조건 `<3.13` | `uv`로 3.12 환경 | https://pypi.org/pypi/AutoRAG/json |
| `pip`이 의존성 해석에 실패("exceeded maximum depth") | 0.3.16에서 보고, 닫힘 | `uv pip` 사용. 최신판 재발 여부는 설치 담당이 확인 | https://github.com/Marker-Inc-Korea/AutoRAG/issues/1125 |
| 설치가 오래 걸리고 불필요한 패키지가 많음 | 닫힘 | `[all]`, `[parse]` 금지. `[ko]`만 | https://github.com/Marker-Inc-Korea/AutoRAG/issues/1101 |
| `pydantic`과 `vllm` 충돌 | 닫힘 | `vllm` 추가 설치 안 함 | https://github.com/Marker-Inc-Korea/AutoRAG/issues/1138 |
| Windows 설치가 어렵다는 요청 | 닫힘 | WSL에서 실행 | https://github.com/Marker-Inc-Korea/AutoRAG/issues/786 |
| `kiwipiepy`가 없으면 import 오류 | 닫힘 | `[ko]` 설치 | https://github.com/Marker-Inc-Korea/AutoRAG/issues/841 |
| `ko_kiwi`의 `UnicodeDecodeError` | 닫힘. 해당 토큰을 공백으로 처리하는 코드 확인 | 이모지·한자 포함 문장 점검 | https://github.com/Marker-Inc-Korea/AutoRAG/issues/1107 |
| Cohere 재정렬 인자 오류 | 0.3.17에서 보고, 닫힘 | Cohere를 쓰지 않음 | https://github.com/Marker-Inc-Korea/AutoRAG/issues/1142 |
| 노트북·API 서버의 이벤트 루프 오류 | 문서에 안내 | 별도 프로세스로 실행 | https://marker-inc-korea.github.io/AutoRAG/troubleshooting.html |

**kiwipiepy 버전** · PyPI 최신은 `0.26.0`(2026-12-14)이다. 저장소의 `uv.lock`은 `0.23.2`로 고정돼 있다. 0.24~0.26 사이에 언어 모델과 오분석이 바뀌었으므로 같은 문장도 토큰이 달라질 수 있다(https://github.com/bab2min/kiwipiepy/releases). 실험과 앱이 모두 `ko_kiwi`를 쓰게 되면 두 환경을 같은 버전으로 맞춘다. 0.26.0에는 Python 3.14용 리눅스 휠이 있다(https://pypi.org/pypi/kiwipiepy/json).

`AutoRAG-legacy` 저장소의 이슈는 검색 시점에 0건이었다. 위 이슈는 분리 전 저장소의 기록이다.

---

## 9. 남은 불확실성

1. 이 노트의 YAML은 문서와 소스로 대조했지만 **실행하지 않았다.**
2. `ko_kiwi`, `ko_okt`가 우리 24문항에서 몇 개를 맞히는지 모른다. 이 PC에 kiwipiepy가 없어 계산하지 못했다.
3. 장소 인식 정확도를 재지 않았다. "은행점", "본점", "라운지" 같은 별칭을 틀리면 ① 경로는 조용히 틀린 근거를 준다. **별칭 시험이 검색 튜닝보다 급하다.**
4. 개발 질문은 자료를 보고 만든 것이다. 오타, 근거가 없는 질문, 모르는 가게가 거의 없다.
5. CPU에서의 임베딩·재정렬 지연은 공개 수치를 찾지 못했다.
6. SIGIR 2002와 JMLR 2010은 초록만 읽었다. Cohere 재정렬 금액, Solar Embedding 2의 한국어 점수, Kanana-2 임베딩의 점수는 확인하지 못했다.
