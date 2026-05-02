"""Pretty terminal output using rich."""

from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.text import Text

console = Console()

CURRENCY_SYMBOLS = {"INR": "Rs.", "USD": "$", "EUR": "E"}


def _fmt_cost(amount: float, currency: str) -> str:
    sym = CURRENCY_SYMBOLS.get(currency, currency)
    if currency == "INR":
        # Indian number formatting
        if amount >= 100000:
            return f"{sym}{amount / 100000:,.1f}L"
        elif amount >= 1000:
            return f"{sym}{amount:,.0f}"
        else:
            return f"{sym}{amount:,.0f}"
    return f"{sym}{amount:,.0f}"


def _verdict_style(verdict: str) -> tuple[str, str]:
    """Return (color, label) for verdict."""
    v = verdict.upper()
    if v == "REPLACE":
        return "green", "REPLACE"
    elif v == "KEEP":
        return "red", "KEEP"
    else:
        return "yellow", "PARTIAL"


def print_analysis(data: dict) -> None:
    """Print the full analysis report."""
    currency = data.get("currency", "USD")
    color, label = _verdict_style(data["verdict"])
    savings_pct = data.get("savings_pct", 0)

    # Build the savings bar
    bar_width = 20
    filled = int(bar_width * savings_pct / 100)
    bar = f"[{color}]{'█' * filled}[/{color}]{'░' * (bar_width - filled)}"

    # Break-even text
    if data["break_even_months"] == float("inf"):
        breakeven_text = "Never (no savings)"
    elif data["break_even_months"] <= 1:
        breakeven_text = "< 1 month"
    else:
        breakeven_text = f"~{data['break_even_months']} months"

    lines = [
        f"[bold]Tool:[/bold]           {data['tool']}",
    ]
    if "category" in data:
        lines.append(f"[bold]Category:[/bold]       {data['category']}")
    lines.extend([
        "",
        f"[bold]Current cost:[/bold]   {_fmt_cost(data['original_cost'], currency)}/month",
        f"[bold]AI alternative:[/bold] {_fmt_cost(data['replacement_cost'], currency)}/month",
        f"[bold]Savings:[/bold]        {_fmt_cost(data['monthly_savings'], currency)}/month ({savings_pct}%)",
        "",
        f"[bold]Build time:[/bold]     ~{data['build_time_days']} days",
        f"[bold]Build cost:[/bold]     {_fmt_cost(data['build_cost'], currency)}",
        f"[bold]Break-even:[/bold]     {breakeven_text}",
        f"[bold]1-year ROI:[/bold]     {_fmt_cost(data['year_savings'], currency)} saved",
        "",
        f"[bold]Tech:[/bold] {data.get('tech', 'N/A')}",
    ])

    if "feasibility_notes" in data:
        lines.append(f"[dim]{data['feasibility_notes']}[/dim]")

    if "source" in data:
        lines.append(f"[dim]Source: {data['source']}[/dim]")

    lines.extend([
        "",
        f"Savings: {bar} {savings_pct}%",
        "",
        f"Verdict: [{color} bold]{label}[/{color} bold]",
    ])

    content = "\n".join(lines)
    panel = Panel(
        content,
        title="[bold]SaaS Replacement Analysis[/bold]",
        border_style=color,
        padding=(1, 2),
    )
    console.print()
    console.print(panel)
    console.print()


def print_known_replacements(replacements: list[dict]) -> None:
    """Print table of all known replacement patterns."""
    table = Table(title="Known SaaS Replacements", show_lines=True)
    table.add_column("SaaS", style="bold")
    table.add_column("Category")
    table.add_column("Cost", justify="right")
    table.add_column("AI Alternative")
    table.add_column("Savings", justify="right", style="green")

    for r in replacements:
        currency = r.get("currency", "USD")
        cost_str = f"{_fmt_cost(r['original_cost'], currency)}/mo"
        table.add_row(
            r["tool"],
            r.get("category", ""),
            cost_str,
            r.get("tech", ""),
            f"{r['savings_pct']}%",
        )

    console.print()
    console.print(table)
    console.print()
    console.print(
        "[dim]Add more to data/replacements.yml and submit a PR![/dim]"
    )
    console.print()
