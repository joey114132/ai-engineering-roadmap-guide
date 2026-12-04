# 레슨 16/03: 하루 요청량 곡선 위에서 고정 크기, 자동 확장, 예약+확장 방식의 비용과 놓친 요청을 재는 용량 계산기
import math

CAP = 50  # requests per second one instance can serve
ON_DEMAND, RESERVED = 1.0, 0.6  # toy prices per instance-hour; real prices are on each cloud's pricing page


def demand() -> list[int]:
    """Requests per second for each hour of one day: a quiet night, a busy midday."""
    return [round(100 + 400 * max(0.0, math.sin(math.pi * (h - 6) / 12))) for h in range(24)]


def need(rps: float, headroom: float = 1.0) -> int:
    return math.ceil(rps * headroom / CAP)


def run(d, counts, reserved: int = 0) -> dict:
    """counts[h] instances run in hour h. The first `reserved` are paid for all day at the reserved price."""
    cost = reserved * 24 * RESERVED + sum(max(0, n - reserved) * ON_DEMAND for n in counts)
    dropped = sum(max(0, x - n * CAP) for x, n in zip(d, counts))
    return {"cost": cost, "dropped": dropped, "share": dropped / sum(d)}


def fixed(d, n: int) -> dict:
    return run(d, [n] * 24)


def autoscale(d, headroom: float = 1.2, reserved: int = 0) -> dict:
    """Each hour, size for the previous hour's load plus headroom: the scaler reacts, it does not predict."""
    counts = [max(reserved, need(d[h - 1], headroom)) for h in range(24)]
    return run(d, counts, reserved) | {"counts": counts}


def breakeven(on_demand: float = ON_DEMAND, reserved: float = RESERVED) -> float:
    """Fraction of the day an instance must be busy before reserving it beats paying by the hour."""
    return reserved / on_demand


if __name__ == "__main__":
    d = demand()
    rows = {"fixed at peak": fixed(d, need(max(d))), "fixed at average": fixed(d, need(sum(d) / 24)),
            "autoscale": autoscale(d), "reserved 2 + autoscale": autoscale(d, reserved=need(min(d)))}
    for name, r in rows.items():
        print(f"{name:<23} cost={r['cost']:6.1f}  dropped={r['share']:.1%}")
    print("reserve when busy more than", f"{breakeven():.0%}", "of the day")
