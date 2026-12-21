"""대전 공공기관의 연도별 신규채용 인원, 지역인재 인원, 신입사원 초임을 알리오 공시에서 뽑는다.

    python scripts/public_hires.py <명단 폴더> <data/daejeon_jobs_20261221>

명단 폴더는 collect_companies.py가 만든 것이다. 결과는 public_hires.csv로 저장한다.
기관 전체(전국) 채용 인원이다. 개인 합격자 정보는 들어 있지 않다.
"""

import csv
import re
import sys
import zipfile
from pathlib import Path
from xml.etree.ElementTree import iterparse

NS = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
YEARS = ["2021", "2022", "2023", "2024", "2025", "2026"]
HIRES = {"일반정규직총신규채용": "정규직", "청년": "청년", "비수도권지역인재": "비수도권인재", "이전지역지역인재": "이전지역인재", "총인턴채용-채용형": "채용형인턴", "총인턴채용-체험형": "체험형인턴"}


def rows(path, number):
    """시트 하나를 줄마다 {열: 값}으로 읽는다."""
    with zipfile.ZipFile(path) as z:
        shared = []
        if "xl/sharedStrings.xml" in z.namelist():
            for _, e in iterparse(z.open("xl/sharedStrings.xml")):
                if e.tag == NS + "si":
                    shared.append("".join(t.text or "" for t in e.iter(NS + "t")))
        for _, e in iterparse(z.open(f"xl/worksheets/sheet{number}.xml")):
            if e.tag != NS + "row":
                continue
            line = {}
            for c in e.iter(NS + "c"):
                v = c.find(NS + "v")
                text = "".join(t.text or "" for t in c.iter(NS + "t")) if v is None else v.text
                line[re.sub(r"\d", "", c.get("r"))] = shared[int(text)] if c.get("t") == "s" else text
            yield line
            e.clear()


def main(lists, data):
    with open(data / "public_institutions.csv", encoding="utf-8-sig", newline="") as f:
        names = {r["기관명"]: r["NPS사업장명"] for r in csv.DictReader(f)}
    table = {n: {} for n in names}
    for sheet in (1, 2):
        for r in rows(lists / "alio_2040" / "data.xlsx", sheet):
            if r.get("A") in table and r.get("D") in HIRES:
                for col, year in zip("EFGHIJ", YEARS):
                    table[r["A"]][f"{HIRES[r['D']]}_{year}"] = r.get(col)
    for r in rows(lists / "alio_20601" / "data.xlsx", 2):
        if r.get("A") in table and r.get("D") == "합계":
            for col, year in zip("EFGHIJ", YEARS):
                table[r["A"]][f"신입초임만원_{year}"] = round(float(r.get(col) or 0) / 10)  # 천원 → 만원
    columns = [f"{k}_{y}" for k in [*HIRES.values(), "신입초임만원"] for y in YEARS]
    with open(data / "public_hires.csv", "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(["기관명", "회사명(원문)", *columns])
        for name in names:
            values = [table[name].get(c) for c in columns]
            w.writerow([name, names[name], *("" if v in (None, "") else round(float(v), 1) if float(v) % 1 else int(float(v)) for v in values)])
    print("기관", len(names), "| 공시 있음", sum(bool(v) for v in table.values()), "| 없음", [n for n, v in table.items() if not v])


if __name__ == "__main__":
    main(Path(sys.argv[1]), Path(sys.argv[2]))
