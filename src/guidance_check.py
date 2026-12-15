"""Compare the latest 2026 Group guidance with 9M actuals. Run: python src/guidance_check.py"""
import csv
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data" / "clean"


def load():
    with open(DATA / "inputs.csv", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def actual(rows, metric, period, unit="USD million"):
    [value] = [r["value"] for r in rows if (r["metric"], r["period"], r["unit"]) == (metric, period, unit)]
    return float(value)


def guidance(rows, metric, unit="USD billion"):
    """[(date, low, high)] in the given unit, oldest first."""
    return sorted(
        (r["published_date"], *map(float, r["value"].split(" to ")))
        for r in rows
        if r["metric"] == f"{metric} guidance" and r["unit"] == unit
    )


def write(name, rows):
    with open(DATA / name, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, rows[0].keys(), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def main():
    rows = load()
    check, history = [], []
    for metric in ("Group EBITDA", "Group EBIT"):
        ytd = actual(rows, metric, "9M 2026")
        q3 = actual(rows, metric, "Q3 2026")
        quarters = sum(actual(rows, metric, q) for q in ("Q1 2026", "Q2 2026", "Q3 2026"))
        assert abs(quarters - ytd) <= 2, f"{metric}: quarters add up to {quarters}, 9M is {ytd}"

        date, low, high = guidance(rows, metric)[-1]
        for point, target in (("low", low), ("mid", (low + high) / 2), ("high", high)):
            target = round(target * 1000)
            need = target - ytd
            check.append({
                "metric": metric, "guidance_date": date, "point": point, "unit": "USD million",
                "fy_target": target, "actual_9m": round(ytd), "q4_needed": round(need),
                "q3_actual": round(q3), "q4_needed_vs_q3": round(need - q3),
                "q4_needed_vs_q3_pct": round((need / q3 - 1) * 100, 1),
            })
        for unit in ("USD billion", "EUR billion"):
            prev = None
            for date, low, high in guidance(rows, metric, unit):
                history.append({
                    "metric": metric, "unit": unit, "date": date, "low": low, "high": high,
                    "change_low": round(low - prev[0], 2) if prev else "",
                    "change_high": round(high - prev[1], 2) if prev else "",
                })
                prev = low, high
    write("guidance_check.csv", check)
    write("guidance_history.csv", history)


if __name__ == "__main__":
    main()
