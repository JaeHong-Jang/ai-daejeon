"""국민연금 자료에 업종이 틀리게 적힌 공공기관과 상장사의 업종을 바로잡는다. 여러 번 돌려도 결과가 같다.

    python scripts/fix_industries.py [data/daejeon_jobs_20261221]

공공기관은 알리오의 주요 기능, 상장사는 KRX KIND의 업종을 따른다. 직무 연결표(job_links.json)의 열쇠도 같이 바꾼다.
"""

import csv
import json
import sys
from pathlib import Path

LAB = ("자연과학 및 공학 연구개발업", "연구개발")
PUBLIC = {
    "한국철도공사": ("철도 운송업", "서비스"), "한국수자원공사": ("수자원 개발 및 수도사업", "서비스"), "한국수력원자력": ("원자력 및 수력 발전업", "서비스"),
    "한국서부발전": ("화력 발전업", "서비스"), "한국가스기술공사": ("가스설비 유지보수 및 엔지니어링", "전문서비스"), "국가철도공단": ("철도시설 건설 및 관리", "건설"),
    "한전원자력연료": ("원자력연료 제조업", "제조-기타"), "한국조폐공사": ("화폐 및 보안인쇄물 제조업", "제조-기타"), "코레일테크": ("철도차량 및 시설 유지보수", "서비스"),
    "충남대학교병원": ("종합병원", "보건·복지"), "한국과학기술원": ("대학교 및 연구기관", "연구개발"), "소상공인시장진흥공단": ("소상공인 지원 공공기관", "공공·단체"),
    "재단법인한국연구재단": ("연구개발 지원 공공기관", "공공·단체"), "(재)연구개발특구진흥재단": ("연구개발특구 지원 공공기관", "공공·단체"),
    "한국원자력안전기술원": ("원자력 안전규제 전문기관", "연구개발"), "한국원자력통제기술원": ("원자력 통제 전문기관", "연구개발"),
    **dict.fromkeys(["한국원자력연구원", "한국생명공학연구원", "기초과학연구원", "한국에너지기술연구원", "한국기계연구원", "한국표준과학연구원", "한국지질자원연구원",
                     "한국과학기술정보연구원", "한국기초과학지원연구원", "한국핵융합에너지연구원"], LAB),
}
MEASURE = ("측정, 시험, 항해, 제어 및 기타 정밀기기 제조업", "반도체·전자")
OPTIC, CHEM, DRUG = ("사진장비 및 광학기기 제조업", "반도체·전자"), ("기타 화학제품 제조업", "제조-기타"), ("기초 의약물질 제조업", "바이오·제약")
MEDICAL, PARTS = ("의료용 기기 제조업", "바이오·제약"), ("전자부품 제조업", "반도체·전자")
LISTED = {
    "쎄트렉아이": ("항공기, 우주선 및 부품 제조업", "기계·로봇"), "디엔에프": CHEM, "펩트론": DRUG, "에이치엔에스하이텍": PARTS, "지노믹트리": LAB, "코셈": MEASURE,
    "신테카바이오": ("소프트웨어 개발 및 공급업", "IT·SW"), "엔솔바이오사이언스": LAB, "오름테라퓨틱": DRUG, "큐로셀": LAB, "와이바이오로직스": LAB, "셀바스헬스케어": MEDICAL,
    "에이치엘비파나진": ("의료용품 및 기타 의약 관련제품 제조업", "바이오·제약"), "엣지파운드리": PARTS, "라이온켐텍": CHEM, "옵트론텍": OPTIC, "토모큐브": OPTIC,
    "프리시젼바이오": MEDICAL, "민테크": MEASURE, "한국캐피탈": ("기타 금융업", "금융"), "네패스": ("반도체 제조업", "반도체·전자"), "나노신소재": CHEM, "한화시스템": PARTS,
    "SK이노베이션": ("석유 정제품 제조업", "제조-기타"),
}
# 본사가 대전이라 전국 직원이 대전으로 신고되는 공기업과 준정부기관
NATIONAL = {"한국철도공사", "한국수자원공사", "한국가스기술공사", "국가철도공단", "소상공인시장진흥공단"}

data = Path(sys.argv[1] if len(sys.argv) > 1 else "data/daejeon_jobs_20261221")
with open(data / "companies.csv", encoding="utf-8-sig", newline="") as f:
    companies = list(csv.DictReader(f))
links = json.loads((data / "job_links.json").read_text(encoding="utf-8"))
seen, moved = set(), {}
for c in companies:
    name = c["회사명(정규화)"]
    public, listed = name in PUBLIC and c["공공기관·출연연"], name in LISTED and c["상장(시장:종목코드)"]
    if name in NATIONAL and c["공공기관·출연연"]:
        c["인원기준"] = "전국(본사 신고)"
    if not (public or listed):
        continue
    seen.add(name)
    old, (industry, group) = f"{name}|{c['업종명']}", (PUBLIC if public else LISTED)[name]
    c["업종명"], c["업종대분류"], c["업종출처"] = industry, group, "알리오 주요 기능" if public else "KRX KIND 상장법인목록"
    if old != (new := f"{name}|{industry}") and old in links:
        moved[old] = new
used = {f"{c['회사명(정규화)']}|{c['업종명']}" for c in companies}
links = {moved.get(k, k): v for k, v in links.items()} | {k: links[k] for k in moved if k in used}
with open(data / "companies.csv", "w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, companies[0])
    w.writeheader()
    w.writerows(companies)
lines = ",\n".join(f"{json.dumps(k, ensure_ascii=False)}: {json.dumps(v)}" for k, v in links.items())
(data / "job_links.json").write_text("{\n" + lines + "\n}", encoding="utf-8")
print("업종을 고친 곳", len(seen), "| 못 찾은 이름", {*PUBLIC, *LISTED} - seen, "| 바꾼 연결표 열쇠", len(moved))
