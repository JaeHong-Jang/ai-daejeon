"""이력서를 줄 번호와 쪽 번호가 붙은 글로 바꾼다. 어디에도 저장하지 않는다."""
import base64
import gzip
import io
import os
import re

import docx
import pymupdf

from .data import DIR

LIMIT = 5 * 1024 * 1024
SAMPLES = {
    "maker": ("maker.md", "만든 사람 이력서", "data_ai"),  # 개인 이력서라 저장소에 없다
    "backend": ("sample_cv_backend.md", "컴퓨터공학과 4학년 (가상 인물)", "backend_web"),
    "mechanical": ("sample_cv_mechanical.md", "기계공학과 4학년 (가상 인물)", "mechanical_robot"),
}


class CvError(ValueError):
    pass


def sample(sid):
    """예시 이력서의 (파일 이름, 내용). 만든 사람 이력서는 파일이 없으면 환경변수(gzip한 뒤 base64)에서 읽고, 둘 다 없으면 None."""
    if sid not in SAMPLES:
        return None
    path = DIR / "sample_cvs" / SAMPLES[sid][0]
    if path.exists():
        return path.name, path.read_bytes()
    try:
        return path.name, gzip.decompress(base64.b64decode(os.environ["MAKER_CV_B64"]))
    except Exception:  # 값이 없거나 잘못 들어가도 첫 화면은 떠야 한다
        return None


def _pages(name, blob):
    ext = name.lower().rsplit(".", 1)[-1]
    if ext == "pdf":
        try:
            with pymupdf.open(stream=blob, filetype="pdf") as d:
                return [p.get_text(sort=True) for p in d]
        except Exception as e:
            raise CvError("PDF를 열지 못했습니다. 암호가 걸려 있거나 파일이 깨졌을 수 있습니다.") from e
    if ext == "docx":
        try:
            d = docx.Document(io.BytesIO(blob))
        except Exception as e:
            raise CvError("DOCX를 열지 못했습니다.") from e
        cells = [" ".join(dict.fromkeys(c.text for c in r.cells)) for t in d.tables for r in t.rows]
        return ["\n".join([p.text for p in d.paragraphs] + cells)]
    if ext in ("md", "txt"):
        for enc in ("utf-8-sig", "cp949"):
            try:
                return [blob.decode(enc)]
            except UnicodeDecodeError:
                continue
        raise CvError("글자를 읽지 못했습니다. UTF-8로 저장해 다시 올려 주세요.")
    raise CvError("PDF, DOCX, TXT, MD 파일만 읽을 수 있습니다.")


def _sentences(text):
    """줄바꿈 없이 붙여 넣은 긴 글은 문장으로 나눈다."""
    if len(text) <= 160:
        return [text]
    parts = [p for p in re.split(r"(?<=[.!?])\s+", text) if p]
    return [p[i:i + 1000] for p in parts for i in range(0, len(p), 1000)]


def _lines(pages):
    out, page = [], 0
    for text in pages:
        page += 1
        for raw in text.splitlines():
            t = raw.strip()
            mark = re.fullmatch(r"\[(\d+)쪽\]", t)
            if mark:
                page = int(mark[1])
                continue
            if not t or t.startswith(">") or set(t) <= set("-=_*"):
                continue
            kind = "p"
            head = re.match(r"(#{1,3})\s+(.*)", t)
            item = re.match(r"[-*•·▪]\s*(.*)", t)
            if head:
                kind, t = f"h{len(head[1])}", head[2]
            elif item:
                kind, t = "li", item[1]
            for part in _sentences(t.replace("**", "")):
                out.append({"n": len(out) + 1, "page": page, "text": part, "kind": kind})
    return out


def read(name, blob):
    if len(blob) > LIMIT:
        raise CvError("5MB보다 작은 파일만 읽을 수 있습니다.")
    lines = _lines(_pages(name, blob))
    if sum(len(x["text"]) for x in lines) < 30:
        raise CvError("글자를 거의 찾지 못했습니다. 그림으로 된 PDF라면 글을 붙여 넣어 주세요.")
    return lines[:600]
