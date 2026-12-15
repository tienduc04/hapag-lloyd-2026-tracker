"""Q4 2026 scenarios around the Q3 freight rate. Run: python src/q4_scenarios.py"""
from guidance_check import actual, guidance, load, write

Q4_VOLUME = 3400  # TTEU, rounded from Q3
SCENARIOS = {"Freight rate -10%": -0.10, "Freight rate flat": 0.0, "Freight rate +10%": 0.10}


def q4_group(q3, metric, rate, volume):
    """Group result in USD million. All Liner costs and other revenue scale with volume."""
    cost = (q3["Liner revenue"] - q3[f"Liner {metric}"]) / q3["volume"] * 1000
    liner = volume * (rate + q3["other_revenue_per_teu"] - cost) / 1000
    return liner + q3[f"Group {metric}"] - q3[f"Liner {metric}"]


def main():
    rows = load()
    q3 = {m: actual(rows, m, "Q3 2026") for m in ("Liner revenue", "Liner EBITDA", "Liner EBIT", "Group EBITDA", "Group EBIT")}
    q3["volume"] = actual(rows, "Liner transport volume", "Q3 2026", "TTEU")
    rate = actual(rows, "Liner average freight rate", "Q3 2026", "USD/TEU")
    q3["other_revenue_per_teu"] = q3["Liner revenue"] / q3["volume"] * 1000 - rate
    cost = {m: (q3["Liner revenue"] - q3[f"Liner {m}"]) / q3["volume"] * 1000 for m in ("EBITDA", "EBIT")}

    for m in ("EBITDA", "EBIT"):  # Q3 inputs must give back the Q3 result
        assert abs(q4_group(q3, m, rate, q3["volume"]) - q3[f"Group {m}"]) < 0.01

    derived = "Derived from Investor Report 9M 2026, p. 2"
    write("assumptions.csv", [
        dict(zip(("assumption", "value", "unit", "source", "certainty", "reason"), a)) for a in (
            ("Q4 average freight rate, base", round(rate), "USD/TEU", "Q3 actual: Quarterly Financial Report 9M 2026, p. 3", "low", "Spot rates are volatile and move results more than any other input."),
            ("Q4 freight rate range", "-10% / 0% / +10%", "vs Q3", "Own choice", "low", "Illustrative range, not a probability statement."),
            ("Q4 transport volume", Q4_VOLUME, "TTEU", "Rounded from Q3 actual of 3383: Quarterly Financial Report 9M 2026, p. 3", "medium", "Quarterly volume ranged from 3203 to 3481 in 2026; capacity is limited."),
            ("Liner cost per TEU before depreciation", round(cost["EBITDA"]), "USD/TEU", derived + ": (revenue - EBITDA) / volume", "medium", "Bunker prices and congestion can move it. Treated as fully variable with volume."),
            ("Liner cost per TEU including depreciation", round(cost["EBIT"]), "USD/TEU", derived + ": (revenue - EBIT) / volume", "medium", "Same as above. Depreciation is mostly fixed, but volume barely changes here."),
            ("Liner other revenue per TEU", round(q3["other_revenue_per_teu"]), "USD/TEU", derived + ": revenue / volume - freight rate", "medium", "Mainly demurrage, detention and vessel space compensation (Investor Report 9M 2026, p. 11)."),
            ("Group EBITDA outside Liner", round(q3["Group EBITDA"] - q3["Liner EBITDA"]), "USD million", derived + ": Group - Liner", "high", "Small and stable compared with Liner."),
            ("Group EBIT outside Liner", round(q3["Group EBIT"] - q3["Liner EBIT"]), "USD million", derived + ": Group - Liner", "high", "Small and stable compared with Liner."),
        )
    ])

    out = []
    for m in ("EBITDA", "EBIT"):
        ytd = actual(rows, f"Group {m}", "9M 2026")
        date, low, high = guidance(rows, f"Group {m}")[-1]
        low, high = low * 1000, high * 1000
        base = q4_group(q3, m, rate, Q4_VOLUME)
        # freight rate at which the full year lands exactly on each end of the range
        edge = [rate + (t - ytd - base) / Q4_VOLUME * 1000 for t in (low, high)]
        for name, change in SCENARIOS.items():
            q4 = q4_group(q3, m, rate * (1 + change), Q4_VOLUME)
            fy = ytd + q4
            out.append({
                "metric": f"Group {m}", "scenario": name, "unit": "USD million",
                "q4_freight_rate_usd_teu": round(rate * (1 + change)), "q4": round(q4), "fy2026": round(fy),
                "guidance_date": date, "guidance_low": round(low), "guidance_high": round(high),
                "vs_guidance": "below" if fy < low else "above" if fy > high else "within",
                "freight_rate_for_low": round(edge[0]), "freight_rate_for_high": round(edge[1]),
            })
    write("q4_scenarios.csv", out)


if __name__ == "__main__":
    main()
