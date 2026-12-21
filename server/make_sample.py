"""예시 합격자 표본을 만든다. 실제 합격자가 아니다. 무작위로 지어낸 값이며 화면에 늘 '예시 표본'으로 표시한다.

실행: python -m server.make_sample
"""
import json
import random
from pathlib import Path

DIR = Path(__file__).resolve().parent.parent / "data" / "daejeon_jobs_20261221"
HOLD = {("필수역량", 3): 0.88, ("필수역량", 2): 0.78, ("필수역량", 1): 0.7, ("우대역량", 3): 0.55, ("우대역량", 2): 0.48, ("우대역량", 1): 0.35}

rnd = random.Random(20261221)
out = {}
for job in json.loads((DIR / "job_profiles.json").read_text(encoding="utf-8")):
    out[job["id"]] = [
        {"have": [x["역량"] for key in ("필수역량", "우대역량") for x in job[key] if rnd.random() < HOLD[key, x["가중치"]]]}
        for _ in range(24)
    ]
note = "시연용 예시. 무작위로 지어낸 값이며 실제 합격자 자료가 아니다."
(DIR / "passers_sample.json").write_text(json.dumps({"sample": True, "설명": note, "표본": out}, ensure_ascii=False, indent=1), encoding="utf-8")
