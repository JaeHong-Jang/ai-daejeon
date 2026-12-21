"""신입 예상 연봉. 국민연금 고지금액으로 계산한 회사 평균과 경총 규모별 신입 평균을 쓴다."""
from .data import SAME_SIZE_AVG, tier

# 경총 2023년 전국 신입 평균 연봉(만 원): 300명 이상 / 30~299명 / 5~29명
BASE = {0: (5001, "300명 이상"), 1: (3595, "30~299명"), 2: (3070, "5~29명")}
MIN_WAGE = 2588  # 2026년 최저임금 10,320원 × 209시간 × 12개월(만 원)
FORMULA = "고지금액 ÷ 가입자 ÷ 9.5% × 12"


def estimate(c):
    if c["official"]:  # 공시된 초임이 있으면 추정하지 않는다
        return {"low": None, "high": None, "avg": c["avg"], "capped": False, "note": f"신입 초임 {c['official']['pay']:,}만 원 (2025년 공시)"}
    if c["capped"]:  # 월 659만 원 상한에 눌린 값이라 범위를 만들지 않는다
        return {"low": None, "high": None, "avg": c["avg"], "capped": True, "note": "상한 도달 · 이보다 높을 수 있음"}
    if c["avg"] < MIN_WAGE:  # 전체 평균이 최저임금보다 낮으면 시간제가 섞인 회사다
        return {"low": None, "high": None, "avg": c["avg"], "capped": False, "note": "시간제 직원이 많아 추정하지 않음"}
    t = tier(c)
    ratio = min(1.3, max(0.7, c["avg"] / SAME_SIZE_AVG[t]))
    mid = max(BASE[t][0] * ratio, MIN_WAGE / 0.88)  # 범위의 아래쪽이 최저임금보다 낮아지지 않게
    low, high = mid * 0.88, mid * 1.12
    high = max(min(high, c["avg"]), low * 1.08)  # 신입이 회사 전체 평균보다 많다고 하지 않는다
    return {"low": round(low / 10) * 10, "high": round(high / 10) * 10, "avg": c["avg"], "capped": False, "note": ""}


def reach(c):
    """희망 연봉과 비교할 값. 공시 초임이나 추정 범위의 위쪽이고, 추정하지 않는 회사는 0이다."""
    if c["official"]:
        return c["official"]["pay"]
    s = estimate(c)
    return s["high"] or (c["avg"] if s["capped"] else 0)


def basis(c):
    t = tier(c)
    base, label = BASE[t]
    if c["official"]:
        text = f"이 기관이 알리오에 공시한 2025년 신입 초임 {c['official']['pay']:,}만 원입니다. 추정한 값이 아닙니다."
    elif c["capped"]:
        text = f"이 회사의 평균은 {c['avg']:,}만 원 이상으로 추정됩니다. 국민연금 상한(월 659만 원)에 닿아 실제는 더 높을 수 있습니다."
    elif c["avg"] < MIN_WAGE:
        text = f"회사 전체 평균 추정 {c['avg']:,}만 원이 최저임금(연 {MIN_WAGE:,}만 원)보다 낮습니다. 시간제 직원이 섞여 있어 신입 연봉을 추정하지 않습니다."
    else:
        text = f"회사 전체 평균 추정 {c['avg']:,}만 원을 대전 같은 규모 회사 평균 {SAME_SIZE_AVG[t]:,.0f}만 원과 비교해, 신입 평균 {base:,}만 원에 반영했습니다. 최저임금보다 낮게는 표시하지 않습니다."
    return {"text": text, "formula": "공시된 값을 그대로 보여 줍니다" if c["official"] else FORMULA, "baseline": base, "baseline_label": f"{label} 신입 평균(2023년 전국, 경총)"}
