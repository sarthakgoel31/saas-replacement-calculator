"""Cost estimation engine for SaaS replacement."""

import math

# Default developer rate (USD/day) for build cost estimation
DEV_RATE_USD = 200
USD_TO_INR = 85


def estimate(analysis: dict) -> dict:
    """Calculate build cost, break-even, and ROI from analysis data."""
    currency = analysis.get("currency", "USD")
    original_cost = analysis["original_cost"]
    replacement_cost = analysis["replacement_cost"]
    build_days = analysis["build_time_days"]

    # Build cost in the tool's currency
    if currency == "INR":
        build_cost = build_days * DEV_RATE_USD * USD_TO_INR
    else:
        build_cost = build_days * DEV_RATE_USD

    monthly_savings = original_cost - replacement_cost
    savings_pct = analysis.get("savings_pct", 0)

    # Break-even
    if monthly_savings > 0:
        break_even_months = math.ceil(build_cost / monthly_savings)
    else:
        break_even_months = float("inf")

    # 1-year ROI
    year_savings = (monthly_savings * 12) - build_cost

    # Verdict logic (override if we have enough data)
    if "verdict" not in analysis:
        if savings_pct >= 70 and build_days <= 30:
            verdict = "REPLACE"
        elif savings_pct < 30 or build_days > 60:
            verdict = "KEEP"
        else:
            verdict = "PARTIAL"
    else:
        verdict = analysis["verdict"]

    return {
        **analysis,
        "build_cost": round(build_cost),
        "monthly_savings": round(monthly_savings),
        "break_even_months": break_even_months,
        "year_savings": round(year_savings),
        "verdict": verdict,
    }
