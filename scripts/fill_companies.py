"""회사가 아닌 항목을 앱 후보에서 빼고, 빈 업종을 공개 명단으로 채우고, 대기업집단 소속을 표시한다.

python scripts/fill_companies.py <companies.csv> <collect_companies.py로 받은 폴더> <국민연금 원본 csv> <나올 폴더>

원래 행은 지우지 않고, 대전에 사업장이 있지만 인원이 본사로 잡힌 큰 회사를 맨 끝에 붙인다. 앱은 현장·용역사업장이 Y이거나 업종확인필요가 Y인 행을 쓰지 않는다.
"""
import csv
import io
import re
import sys
import unicodedata
import zipfile
from collections import Counter, defaultdict
from pathlib import Path
from xml.etree.ElementTree import iterparse

COMPANIES, LISTS, NPS, OUT = map(Path, sys.argv[1:5])
UNKNOWN = ("", "BIZ_NO미존재사업장", "해당없음")

# 회사가 아닌 항목. 병원, 요양원, 복지관, 산학협력단, 재단처럼 실제로 사람을 뽑는 기관은 빼지 않는다.
ORG = re.compile(r"\(주\)|주식회사|\(합자\)|\(유한\)|\(자\)|어린이집|유한회사")
NOT_COMPANY = [
    ("아파트 관리사무소", re.compile(r"아파트|관리사무소|입주자대표")),
    ("일자리사업·활동지원 사업단", re.compile(r"공공근로|일자리사업|공공일자리|지역공동체일자리|자활(근로|사업|팀|도우미)|근로유지형|활동지원|활동보조|돌봄(서비스|기본서비스|지원사업)|아이돌봄|맞춤돌봄|통합돌봄|행정도우미|복지교사|장애인일자리|일반형일자리|기록물정리사업|배치사업|활성화사업")),
    ("강사·계약직 묶음", re.compile(r"강사\)?$|계약직|회계직|공무직|기간제|비정규직|상용직|청년인턴|서비스매니저")),
    ("건설 현장", re.compile(r"현장$|일용")),
]
GOVERNMENT = re.compile(
    r"구청(?!소년)|시청(?!소년)|도청|국세청|교정청|소년원|노동청|병무청|산림청|조달청|기상청|관세청|국가유산청|보훈청|경찰|소방본부|법원|데이터처|데이터청|지식재산처"
    r"|우체국|우편물류|청사관리|보건소|관리청|농산물품질관리원|국가기록원|정보자원관리원|출입국|의회사무처|공소청|육군|자운대|현충원|^대전광역시.*(사업소|사업본부)|국립(중앙과학관|문화유산|자연휴양림)"
)
SCHOOL = re.compile(r"(초등학교|초중학교|중학교|고등학교|유치원|대학교|대학|학교)(\s|\(|-|$)|분교장")
KEEP = re.compile(r"산학협력단|병원|협동조합|학원$")

RULES = [  # 업종명이나 생산품의 낱말로 고르는 앱용 분류. 원래 규칙(데이터 README 7장)을 따른다
    ("도소매", "도매 소매 중개업 판매업 편의점 백화점"),
    ("건설", "공사업 건설업"),
    ("IT·SW", "소프트웨어 프로그래밍 시스템통합 데이터베이스 자료처리 호스팅 포털 정보서비스 통신업 솔루션 플랫폼 S/W SW 앱개발"),
    ("금융", "은행 금융 보험 신용조합 증권 투자"),
    ("보건·복지", "병원 의원 보건업 복지 요양 보육"),
    ("서비스", "운송업 수리업 임대업 폐기물"),
    ("바이오·제약", "의학및약학 생물학 의약 의료용 의료기기 진단 바이오 시약 치과 백신 필러 펩타이드"),
    ("연구개발", "연구개발"),
    ("반도체·전자", "반도체 전자 통신장비 방송장비 영상 디스플레이 인쇄회로 전지 전기장비 전동기 발전기 조명 LED 배전반 변압 측정 분석기 광학 계측 제어장치 제어장비 자동제어 센서 카메라 레이저 안테나 송수신 액정 보안감시 스토리지 DVR CCTV 전원 PCB 수배전"),
    ("기계·로봇", "로봇 기계 금형 공구 밸브 유압 기어 자동차 항공 우주 위성 드론 냉동장비 공조 펌프 압축기 베어링 자동화 설비 장비"),
    ("전문서비스", "엔지니어링 건축설계 측량 컨설팅 회계 광고 디자인 시험 검사및분석 감정 번역 기술서비스"),
    ("제조-기타", "제조업 가공업 인쇄"),
]
BY_NAME = [  # 어느 명단에도 없을 때, 이름에 하는 일이 그대로 드러난 곳만
    ("공공·단체", "지방공기업", r"^대전\S*공사$"),
    ("전문서비스", "법률·특허 서비스업", r"법무법인|특허법인|회계법인|세무법인|노무법인"),
    ("보건·복지", "병원 및 의료기관", r"병원|의원$|의료재단|한의원"),
    ("보건·복지", "사회복지 서비스업", r"복지관|복지센터|복지재단|사회복지법인|요양|어린이집|자립생활센터|장애인|노인|실버|보호작업장|재활|아동|청소년|가족센터|자활센터|사회서비스원|\(복\)"),
    ("서비스", "버스·택시 운송업", r"버스|택시|교통|운수"),
    ("금융", "신용조합 및 저축기관", r"농업협동조합|농협|신용협동조합|신협|새마을금고|저축은행|축산업협동조합|원예농업"),
    ("연구개발", "산학협력 연구개발업", r"산학협력단"),
    ("건설", "건설업", r"건설|종합건축|토건|전력\(주\)|전기공사"),
    ("공공·단체", "협회 및 단체", r"협회|재단법인|\(재\)|재\)|사단법인|\(사\)|사\)|연합회|체육회|교회|대한적십자사|상공회의소|공단|관리단|조합$|진흥원|재단$|연합회|박물관|예술의전당|미술관"),
]


MANUAL = {"서비스탑": ("콜센터 및 텔레마케팅 서비스업", "서비스", "https://dealsite.co.kr/articles/129808")}


def norm(name):
    s = unicodedata.normalize("NFKC", name or "")
    s = re.sub(r"주식회사|\(주\)|\(株\)|㈜", "", s)
    return re.sub(r"\s+", "", s).upper()


def group_of(name):
    return groups.get(name) or groups.get(re.sub("^SK", "에스케이", name), "")


def rows(path):
    raw = path.read_bytes()
    for enc in ("utf-8-sig", "cp949"):
        try:
            return list(csv.DictReader(io.StringIO(raw.decode(enc))))
        except UnicodeDecodeError:
            continue
    return list(csv.DictReader(io.StringIO(raw.decode("cp949", "replace"))))


def sheet(path):
    """엑셀의 모든 시트를 {열: 값} 줄로 읽는다."""
    z, shared = zipfile.ZipFile(path), []
    for _, e in iterparse(z.open("xl/sharedStrings.xml")):
        if e.tag.endswith("}si"):
            shared.append("".join(t.text or "" for t in e.iter() if t.tag.endswith("}t")))
    for name in sorted(n for n in z.namelist() if n.startswith("xl/worksheets/sheet")):
        for _, e in iterparse(z.open(name)):
            if e.tag.endswith("}row"):
                line = {}
                for c in e:
                    v = next((x.text for x in c if x.tag.endswith("}v")), "") or ""
                    line[re.match("[A-Z]+", c.get("r"))[0]] = shared[int(v)] if c.get("t") == "s" and v else v
                yield line


def category(text):
    flat = re.sub(r"\s+", "", unicodedata.normalize("NFKC", text)).upper()
    return next((cat for cat, words in RULES if any(w.upper() in flat for w in words.split())), "")


def why_not(name, public):
    n = unicodedata.normalize("NFKC", name)
    if public:
        return ""
    for label, pat in NOT_COMPANY:
        if pat.search(n):
            return label
    if KEEP.search(n) or ORG.search(n):
        return ""
    if GOVERNMENT.search(n):
        return "정부·지자체"
    return "학교" if SCHOOL.search(n) else ""


companies = rows(COMPANIES)
known = defaultdict(list)  # 정규화한 이름 → (업종명, 분류, 출처)


def learn(name, industry, source, make=lambda t: t):
    industry = re.sub(r"\s+", " ", (industry or "").strip())
    if industry and category(industry):
        known[norm(name)].append((make(industry), category(industry), source))


print("명단 읽기")
siblings = {}
hq = defaultdict(list)
biz = defaultdict(set)  # 이름이 같은 다른 회사를 가려내는 데 쓴다
with open(NPS, encoding="cp949", errors="replace", newline="") as f:
    r = csv.reader(f)
    next(r)
    for x in r:
        if len(x) < 22 or x[3] != "1" or x[12] != "1":
            continue
        biz[norm(x[1])].add(x[2].strip())
        if x[14].strip() not in UNKNOWN:
            siblings.setdefault((norm(x[1]), x[2].strip()), x[14].strip())
        if x[9] != "30" and int(x[18]) >= 100:
            hq[norm(x[1])].append(x)

in_daejeon = defaultdict(set)  # 대전에 사업장이 있다고 나온 이름 → 출처
for r in rows(LISTS / "venture" / "data.bin"):
    if "대전" in r["주소"]:
        learn(r["업체명"], r["업종명(11차)"], "벤처기업명단 2026-04")
for r in rows(LISTS / "venture_dj" / "data.bin"):
    learn(r["업체명"], r["업종명"], "대전 벤처기업 현황")
for r in rows(LISTS / "factory_dj" / "data.bin"):
    learn(r["업체명"], re.sub(r"\s*\(\d+\)", "", r["업종"]), "대전 공장현황")
factory = next(p for p in (LISTS / "factory" / "x").glob("*.csv") if p.stat().st_size > 1e6)
for r in rows(factory):
    addr = next(v for k, v in r.items() if "주소" in k)
    if "대전광역시" in (addr or ""):
        gu = re.search(r"대전광역시\s+(\S+구)", addr)
        in_daejeon[norm(r["회사명"])].add(("전국등록공장현황 2025-12", gu[1] if gu else ""))
        product = (r["생산품"] or "").strip()
        known[norm(r["회사명"])].append((f"제조업({product[:30]})" if product else "제조업", category(product) if category(product) not in ("", "도소매", "건설", "금융", "서비스", "연구개발") else "제조-기타", "전국등록공장현황 2025-12"))
for r in rows(LISTS / "innobiz" / "data.bin"):
    if r["지역"] == "대전":
        learn(r["업체명"], r["주생산품"], "이노비즈 생산품 목록 2026-07", lambda t: f"생산품: {t[:30]}")
for r in rows(LISTS / "innopolis" / "data.bin"):
    if r["지역"] == "대덕":
        in_daejeon[norm(r["기관명"])].add(("대덕특구 입주기업 2026-08", ""))
for r in sheet(LISTS / "complex_dj" / "data.bin"):
    for v in r.values():
        if re.search(r"\(주\)|㈜|주식회사", v):
            in_daejeon[norm(v)].add(("대전 산업단지 입주기업", ""))

groups, group = {}, ""
for r in sheet(LISTS / "groups" / "data.xlsx"):
    if r.get("B", "").strip().isdigit():
        group = r.get("C", "").strip()
    for col in ("F", "H"):
        if group and r.get(col, "").strip() and "명단" not in r[col]:
            groups[norm(r[col])] = group

listed, listed_industry = {}, {}
page = (LISTS / "krx" / "kind.xls").read_bytes().decode("cp949", "replace")
for line in re.findall(r"<tr.*?</tr>", page, re.S)[1:]:
    cell = [re.sub(r"<[^>]+>|&nbsp;", "", x).strip() for x in re.findall(r"<td[^>]*>(.*?)</td>", line, re.S)]
    listed[norm(cell[0])], listed_industry[norm(cell[0])] = f"{cell[1]}:{cell[2]}", cell[3]
public_type = {norm(r["B"]): r["C"] for r in sheet(LISTS / "alio" / "data.xlsx") if r.get("B") and r.get("C")}

dropped, filled, left = Counter(), Counter(), []
for c in companies:
    public, name = c["공공기관·출연연"], c["회사명(원문)"]
    c["제외사유"], c["업종출처"] = "", "" if c["업종확인필요"] == "Y" else "국민연금"
    if c["현장·용역사업장"] == "Y":
        c["제외사유"] = "건설 현장·용역"
    elif reason := why_not(name, public):
        c["제외사유"], c["현장·용역사업장"] = reason, "Y"
        dropped[reason] += int(c["가입자수"]) >= 10
    if c["업종확인필요"] == "Y":
        key, plain = c["회사명(정규화)"], unicodedata.normalize("NFKC", name)
        hit = None
        if "출연" in public or re.search(r"연구원|연구소", plain) and public:
            hit = ("자연과학 및 공학 연구개발업", "연구개발", "공공기관·출연연 목록")
        elif public:
            hit = ("공공기관", "공공·단체", "공공기관·출연연 목록")
        elif key in MANUAL:
            hit = MANUAL[key]
        elif known.get(key):
            hit = known[key][0]
        else:
            hit = next(((label, cat, "회사 이름") for cat, label, pat in BY_NAME if re.search(pat, plain)), None)
            if not hit and (s := siblings.get((key, c["사업자번호앞6자리"]))):
                hit = (s, category(s) or "서비스", "국민연금 같은 회사 다른 사업장")
        if hit:
            c["업종명"], c["업종대분류"], c["업종출처"] = hit
            c["업종확인필요"] = ""
            filled[hit[2]] += int(c["가입자수"]) >= 10
        elif c["현장·용역사업장"] != "Y" and int(c["가입자수"]) >= 10:
            left.append(c)
    base = re.sub(r"(대전|충청|중부|기술|중앙)?(R&D|연구|사업|공장|지점|지사|본부|캠퍼스|제\d).*$", "", c["회사명(정규화)"].split("-")[0])
    whole = c["회사명(정규화)"]
    own = whole if group_of(whole) else base
    # 이름만 같은 작은 회사는 표시하지 않는다. 공장·연구소는 본사와 사업자번호가 달라서 이름으로 맞춘다
    sure = own != whole or int(c["가입자수"]) >= 50 or biz[own] <= {c["사업자번호앞6자리"]}
    c["대기업집단"] = group_of(own) if sure else ""
    c["인원기준"] = "대전 신고"

here = {c["회사명(정규화)"] for c in companies}
away = []
for name, src in in_daejeon.items():
    found = hq.get(name, [])
    if len(name) < 3 or any(h.startswith(name) for h in here) or len(biz[name]) != 1 or not found:
        continue  # 이름이 같은 회사가 전국에 하나뿐일 때만
    x = max(found, key=lambda v: int(v[18]))
    n, new, lost = int(x[18]), int(x[20]), int(x[21])
    month = int(x[19]) / n / 0.095
    if n < 300 and not group_of(name):
        continue
    industry = x[14].strip()
    hit = (industry, category(industry) or "서비스", "국민연금") if industry not in UNKNOWN else (known.get(name) or [None])[0]
    if not hit and category(listed_industry.get(name, "")):
        hit = (listed_industry[name], category(listed_industry[name]), "KRX KIND 상장법인목록")
    found_public = public_type.get(name, "")
    code = listed.get(name) or listed.get(re.sub("^엘지", "LG", re.sub("^에스케이", "SK", name)), "")
    away.append({**dict.fromkeys(companies[0], ""), "회사명(원문)": f"{x[1].strip()} [전국 인원]", "회사명(정규화)": name, "업종코드": x[13], "업종명": hit[0] if hit else "", "업종대분류": hit[1] if hit else "미분류",
                 "업종확인필요": "" if hit else "Y", "시군구": next((g for _, g in sorted(src) if g), "대덕특구"), "가입자수": n, "신규취득": new, "상실": lost, "순증": new - lost, "월고지금액": x[19],
                 "추정월보수(1인)": round(month), "추정연봉(만원)": round(month * 12 / 10000), "연봉추정메모": f"대전 인원은 알 수 없음. 본사 신고({' '.join(x[5].split()[:2])}) 전국 기준. 대전 사업장 근거: {' / '.join(sorted({s for s, _ in src}))}",
                 "국민연금적용일자": x[15], "업력(년)": round(((2026 - int(x[15][:4])) * 12 + 10 - int(x[15][5:7])) / 12, 1), "규모구간": "300+" if n >= 300 else "50-299", "사업자번호앞6자리": x[2],
                 "상장(시장:종목코드)": code, "상장(시장:종목코드)_매칭방법": "정규화명 완전일치" if code else "",
                 "공공기관·출연연": found_public, "공공기관·출연연_매칭방법": "정규화명 완전일치" if found_public else "", "제외사유": "", "업종출처": hit[2] if hit else "", "대기업집단": group_of(name), "인원기준": "전국(본사 신고)"})
away.sort(key=lambda a: -a["가입자수"])
companies += away

OUT.mkdir(parents=True, exist_ok=True)
with open(OUT / "companies.csv", "w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, list(companies[0]))
    w.writeheader()
    w.writerows(companies)

app = [c for c in companies if c["현장·용역사업장"] != "Y" and c["업종확인필요"] != "Y" and int(c["가입자수"]) >= 10]
print("앱 회사", len(app), "| 뺀 항목(10인 이상)", dict(dropped), "| 업종 채움(10인 이상)", dict(filled), "| 업종 못 채움", len(left))
print("대기업집단", len({n for n in groups}), "계열사 중 앱에", sum(bool(c["대기업집단"]) for c in app))

print("본사가 다른 지역인 대기업·중견 규모", len(away), "| 대기업집단 소속", sum(bool(a["대기업집단"]) for a in away))
with open(OUT / "unfilled.csv", "w", encoding="utf-8-sig", newline="") as f:
    w = csv.writer(f)
    w.writerows([["회사명", "가입자수", "사업자번호앞6자리"], *[[c["회사명(원문)"], c["가입자수"], c["사업자번호앞6자리"]] for c in sorted(left, key=lambda c: -int(c["가입자수"]))]])
