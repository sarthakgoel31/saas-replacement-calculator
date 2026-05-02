"""Analyze a SaaS tool and find AI replacement options."""

import json
import os
from pathlib import Path
from typing import Optional

import yaml
from google import genai


DATA_DIR = Path(__file__).parent.parent / "data"
REPLACEMENTS_FILE = DATA_DIR / "replacements.yml"


def load_known_replacements() -> list[dict]:
    """Load pre-seeded replacement patterns from YAML."""
    if not REPLACEMENTS_FILE.exists():
        return []
    with open(REPLACEMENTS_FILE) as f:
        data = yaml.safe_load(f)
    return data.get("known_replacements", [])


def find_known_replacement(tool_name: str) -> Optional[dict]:
    """Check if we already have data for this tool."""
    replacements = load_known_replacements()
    for r in replacements:
        if r["tool"].lower() == tool_name.lower():
            return r
    return None


def analyze_with_gemini(tool_name: str, monthly_cost: float, currency: str) -> dict:
    """Use Gemini to analyze a SaaS tool and suggest AI replacements."""
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError(
            "GEMINI_API_KEY not set. Export it or add to .env file.\n"
            "Get a free key at https://aistudio.google.com/apikey"
        )

    client = genai.Client(api_key=api_key)

    prompt = f"""Analyze the SaaS tool "{tool_name}" which costs {currency} {monthly_cost:,.0f}/month.

Return a JSON object with exactly these fields:
{{
  "tool": "{tool_name}",
  "category": "brief category name",
  "core_features": ["list of 3-5 core features"],
  "replacement_tech": "concise tech stack for AI replacement (e.g. 'Whisper STT + GPT-4o-mini + FastAPI')",
  "replacement_cost": estimated monthly cost in {currency} as a number,
  "build_time_days": estimated days for a senior dev to build,
  "feasibility_notes": "1-2 sentences on what's easy vs hard to replace",
  "verdict": "REPLACE or KEEP or PARTIAL"
}}

Rules:
- replacement_cost should be realistic (hosting on Hetzner/Render free tier, API costs at moderate usage)
- build_time_days should be honest (weekend project = 2, complex = 30+)
- verdict: REPLACE if >70% savings and <30 days build, KEEP if <30% savings or >60 days, PARTIAL otherwise
- Return ONLY the JSON, no markdown formatting"""

    response = client.models.generate_content(
        model="gemini-2.0-flash",
        contents=prompt,
    )

    text = response.text.strip()
    # Strip markdown code fences if present
    if text.startswith("```"):
        text = text.split("\n", 1)[1]
        if text.endswith("```"):
            text = text[: text.rfind("```")]
        text = text.strip()

    result = json.loads(text)
    result["original_cost"] = monthly_cost
    result["currency"] = currency
    result["savings_pct"] = round(
        (1 - result["replacement_cost"] / monthly_cost) * 100
    ) if monthly_cost > 0 else 0
    result["tech"] = result.pop("replacement_tech", result.get("tech", "Custom AI stack"))

    return result
