"""
SaaS Replacement Calculator CLI.

Usage:
  python -m src --tool "Call Analytics SaaS" --cost 60000 --currency INR
  python -m src --tool "Intercom" --cost 300
  python -m src --tool "Notion" --cost 10 --currency USD
  python -m src --list
"""

import argparse
import sys

from .analyzer import analyze_with_gemini, find_known_replacement, load_known_replacements
from .estimator import estimate
from .reporter import console, print_analysis, print_known_replacements


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="saas-replacement-calculator",
        description="Should you replace that SaaS with AI? Find out in 10 seconds.",
    )
    parser.add_argument("--tool", type=str, help="Name of the SaaS tool to analyze")
    parser.add_argument("--cost", type=float, help="Monthly cost of the SaaS tool")
    parser.add_argument(
        "--currency", type=str, default="USD", help="Currency (USD, INR, EUR). Default: USD"
    )
    parser.add_argument("--list", action="store_true", help="List all known replacements")

    args = parser.parse_args()

    if args.list:
        replacements = load_known_replacements()
        if not replacements:
            console.print("[red]No known replacements found.[/red]")
            sys.exit(1)
        print_known_replacements(replacements)
        return

    if not args.tool or args.cost is None:
        parser.print_help()
        sys.exit(1)

    tool_name = args.tool
    monthly_cost = args.cost
    currency = args.currency.upper()

    # Check known replacements first
    known = find_known_replacement(tool_name)
    if known:
        console.print(f"[dim]Found in known replacements database.[/dim]")
        analysis = {
            **known,
            "original_cost": known.get("original_cost", monthly_cost),
            "currency": known.get("currency", currency),
        }
    else:
        console.print(f"[dim]Not in database. Analyzing with Gemini...[/dim]")
        try:
            analysis = analyze_with_gemini(tool_name, monthly_cost, currency)
        except RuntimeError as e:
            console.print(f"[red]{e}[/red]")
            sys.exit(1)
        except Exception as e:
            console.print(f"[red]Gemini analysis failed: {e}[/red]")
            sys.exit(1)

    result = estimate(analysis)
    print_analysis(result)


if __name__ == "__main__":
    main()
