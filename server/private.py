"""Claude에 보내기 전에 이름, 연락처, 개인 링크를 ○로 가린다. 글자 수를 그대로 두어 인용 위치가 어긋나지 않는다."""
import re

KNOWN = re.compile(
    r"[\w.+-]+@[\w-]+\.[\w.]+"
    r"|(?<!\d)(?:\+82[- .]*\(?0?\)?|0)1[016-9][- .)]*\d{3,4}[- .]*\d{4}(?!\d)"  # 휴대전화
    r"|(?<!\d)0(?:2|[3-6]\d|70)[-.)] ?\d{3,4}[-.]\d{4}(?!\d)"  # 일반 전화
    r"|(?<!\d)\d{6}-[1-8]\d{6}(?!\d)"  # 주민등록번호
    r"|(?:https?://|www\.)[^\s|·,)]+"
    r"|(?:github|gitlab|linkedin|velog|instagram|notion)\.(?:com|io|so)/[^\s|·,)]+|[\w-]+\.(?:github\.io|tistory\.com|notion\.site)[^\s|·,)]*"
    r"|생년월일\s*[:：]?\s*[\d.\-/년월일 ]+|학번\s*[:：]?\s*\d+|(?:주소|거주지|address|date of birth)\s*[:：][^|·\n]+", re.I)
SURNAMES = "김이박최정강조윤장임한오서신권황안송류유홍전고문양손배백허남심노하곽성차주우구민나진지엄채원천방공현함변염여추도소석선설마길연위표명기반왕금옥육인맹제모탁국어은편용"
TITLE = re.compile(r"이력서|자기소개서|경력기술서|포트폴리오|curriculum vitae|r[eé]sum[eé]|\bcv\b", re.I)
JOB = re.compile(r"신입|경력|백엔드|프론트|지원|인턴|전공|학년|engineer|developer|scientist|analyst|designer|student|university|backend|frontend|data|software|web", re.I)
LABEL = re.compile(r"^\W*(?:이름|성명|name)\s*[:：]?\s+([가-힣]{3,4}(?![가-힣])|[가-힣]{2}(?![가-힣]| [가-힣]{2,}\s*$)|[가-힣](?: [가-힣]){1,3}(?![가-힣])|[A-Z][a-z]+(?:[ -][A-Z][a-z]+){1,2})", re.I)


def _names(texts):
    """맨 윗줄(제목 '이력서'는 건너뛴다)과 '이름:' 칸에서 이름을 찾는다."""
    top = next((t for t in (TITLE.sub(" ", KNOWN.sub("|", t)).strip(" #*-|·") for t in texts) if t), "")
    parts = [p for p in re.split(r"[|/·,()\[\]]", top) if not re.search(r"\d", p) and not JOB.search(p)] + [m[1] for m in map(LABEL.match, texts) if m]
    out = set()
    for p in parts:
        ko, en = re.findall(r"[가-힣]+", p), re.findall(r"[A-Za-z-]+", p)
        if len(ko) > 1 and all(len(w) == 1 for w in ko):  # 홍 길 동
            ko = ["".join(ko)]
        if len(ko) == 1 and 2 <= len(ko[0]) <= 4 and ko[0][0] in SURNAMES:
            out.add(r"\s*".join(ko[0]) if len(ko[0]) > 2 else rf"(?<![가-힣]){ko[0]}(?![가-힣])")
        if 2 <= len(en) <= 3 and all(w[0].isupper() for w in en):
            out |= {rf"(?<![A-Za-z]){re.escape(w)}(?![A-Za-z])" for w in en if len(w) > 2}
    return [re.compile(p, re.I) for p in out]


def hide(text, names=()):
    for p in (KNOWN, *names):
        text = p.sub(lambda m: re.sub(r"\S", "○", m[0]), text)
    return text


def hide_all(texts):
    names = _names(texts)
    return [hide(t, names) for t in texts]
