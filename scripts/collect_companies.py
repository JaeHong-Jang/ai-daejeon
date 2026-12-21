"""공공데이터포털, 알리오, KRX, 공정위의 공개 명단을 로그인 없이 내려받는다.

python scripts/collect_companies.py <받을 폴더>
받은 원본은 저장소에 올리지 않는다. 업종 채우기는 scripts/fill_companies.py가 한다.
"""
import io
import json
import re
import sys
import zipfile
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import quote

PORTAL = "https://www.data.go.kr"
LISTS = {
    "venture": ("15084581", "중소벤처기업부 벤처기업명단"),
    "factory": ("15105482", "한국산업단지공단 전국등록공장현황"),
    "factory_dj": ("15029058", "대전광역시 공장현황"),
    "complex_dj": ("15063355", "대전광역시 산업단지 입주기업 현황"),
    "innopolis": ("15083254", "연구개발특구진흥재단 특구 입주기업 현황"),
    "promising_dj": ("15077571", "대전광역시 유망중소기업 선정현황"),
    "venture_dj": ("15077573", "대전광역시 벤처기업 현황"),
    "innobiz": ("15134641", "중소벤처기업부 기술혁신형 중소기업 생산품 목록"),
}
ALIO = "https://www.alio.go.kr/download/statisticsDown.json?f=a.xlsx&s="
DIRECT = {
    "alio": (f"{ALIO}general_status_2026.xlsx", "data.xlsx", "알리오 공공기관 일반현황 2026"),
    "alio_2040": (f"{ALIO}excelDrop2040.xlsx", "data.xlsx", "알리오 신규채용 현황"),
    "alio_20601": (f"{ALIO}excelDrop20601.xlsx", "data.xlsx", "알리오 직원 평균보수·신입사원 초임"),
    "alio_21401": (f"{ALIO}excelDrop21401.xlsx", "data.xlsx", "알리오 일·가정 양립 지원제도 운영현황"),
    "krx": ("https://kind.krx.co.kr/corpgeneral/corpList.do?method=download&searchType=13", "kind.xls", "KRX KIND 상장법인목록"),
    "groups": ("https://eiec.kdi.re.kr/policy/callDownload.do?num=280329&filenum=2", "press.zip", "공정거래위원회 2026년 공시대상기업집단 지정 결과"),
}


def fetch(url, timeout=90):
    req = urllib.request.Request(url, headers={"User-Agent": "DaejeonJobs/1.0"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read(), r.headers


def download(key, out):
    pk, title = LISTS[key]
    folder = out / key
    folder.mkdir(parents=True, exist_ok=True)
    page = fetch(f"{PORTAL}/data/{pk}/fileData.do")[0].decode("utf-8", "replace")
    detail = re.search(rf"fn_fileDataDown\('{pk}', '(uddi:[0-9a-f-]+)'", page) or re.search(r"(uddi:[0-9a-f-]+)", page)
    if not detail:
        return key, title, "파일 없음(외부 링크이거나 API만 있음)"
    meta = json.loads(fetch(f"{PORTAL}/tcs/dss/selectFileDataDownload.do?publicDataPk={pk}&publicDataDetailPk={detail[1]}&fileDetailSn=1")[0])
    if not meta.get("atchFileId"):
        return key, title, "파일 없음(외부 링크이거나 API만 있음)"
    data, headers = fetch(f"{PORTAL}/cmm/cmm/fileDownload.do?atchFileId={meta['atchFileId']}&fileDetailSn=1")
    name = (headers.get("Content-Disposition") or "").encode("latin-1", "replace").decode("utf-8", "replace")
    (folder / "data.bin").write_bytes(data)
    (folder / "source.txt").write_text(f"{title}\n{PORTAL}/data/{pk}/fileData.do\n{name}\n", encoding="utf-8")
    return key, title, f"{len(data):,}바이트 {name[-70:]}"


def direct(key, out):
    url, name, title = DIRECT[key]
    folder = out / key
    folder.mkdir(parents=True, exist_ok=True)
    data = fetch(quote(url, safe=":/?&=%"))[0]
    (folder / name).write_bytes(data)
    if key == "groups":  # 묶음 안의 별첨5(계열회사 현황)만 꺼낸다
        with zipfile.ZipFile(io.BytesIO(data)) as z:
            inner = next(i for i in z.infolist() if "별첨5" in _name(i))
            (folder / "data.xlsx").write_bytes(z.read(inner))
    return key, title, f"{len(data):,}바이트"


def _name(info):
    try:
        return info.filename.encode("cp437").decode("cp949")
    except UnicodeError:
        return info.filename


def unpack_factory(out):
    with zipfile.ZipFile(out / "factory" / "data.bin") as z:
        big = max(z.infolist(), key=lambda i: i.file_size)
        (out / "factory" / "x").mkdir(exist_ok=True)
        (out / "factory" / "x" / "factory.csv").write_bytes(z.read(big))


def safe(key, out):
    try:
        return download(key, out) if key in LISTS else direct(key, out)
    except Exception as e:
        return key, (LISTS.get(key) or DIRECT[key])[-1], f"실패: {e!r}"


if __name__ == "__main__":
    target = Path(sys.argv[1])
    with ThreadPoolExecutor(4) as pool:
        for row in pool.map(lambda k: safe(k, target), [*LISTS, *DIRECT]):
            print(*row, sep=" | ")
    unpack_factory(target)
