<p align="center">
  <h1 align="center">saas-replacement-calculator</h1>
  <p align="center"><strong>Should you replace that SaaS with AI? Find out in 10 seconds.</strong></p>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/python-3.10+-3776AB?logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Gemini-powered-4285F4?logo=google&logoColor=white" />
  <img src="https://img.shields.io/badge/license-MIT-blue" />
</p>

---

Every SaaS tool is just an API wrapper with a dashboard. Some of them charge $500/month for what you could build in a weekend with AI.

This tool tells you which ones.

## Quick Start

```bash
pip install -r requirements.txt
export GEMINI_API_KEY=your_key_here

# Check if your call-analytics tool is worth replacing
python -m src --tool "Call Analytics SaaS" --cost 60000 --currency INR

# Check Intercom
python -m src --tool "Intercom" --cost 300

# See all known replacements
python -m src --list
```

## Example Output

```
┌──────────────────────────────────────────────────┐
│           SaaS Replacement Analysis              │
├──────────────────────────────────────────────────┤
│ Tool:           Call Analytics SaaS               │
│ Current cost:   Rs.60,000/month                  │
│ AI alternative: Rs.3,670/month                   │
│ Savings:        Rs.56,330/month (94%)            │
│ Build time:     ~14 days                         │
│ Break-even:     < 1 month                        │
│ 1-year ROI:     Rs.4,34,960 saved                │
│                                                  │
│ Tech: Deepgram STT + Grok LLM + FastAPI          │
│                                                  │
│ Verdict: ████████████████████ REPLACE            │
└──────────────────────────────────────────────────┘
```

## How It Works

| Step | What happens |
|---|---|
| 1 | Checks against a database of known SaaS replacement patterns |
| 2 | If unknown, uses Gemini to analyze the tool's core features |
| 3 | Estimates build time, monthly cost, and break-even timeline |
| 4 | Gives a REPLACE / KEEP / PARTIAL verdict |

## Known Replacements

| SaaS | Category | Cost | AI Alternative | Savings |
|---|---|---|---|---|
| Call analytics SaaS | Call Analytics | Rs.60K/mo | Deepgram + Grok | 94% |
| Intercom | Support Chat | $300/mo | RAG + GPT-4o-mini | 95% |
| Mixpanel | Analytics | $200/mo | PostHog self-hosted | 100% |
| Jasper | AI Writing | $99/mo | Claude API direct | 95% |
| UiPath | RPA | $420/mo | n8n + AI agents | 88% |

## Architecture

```
src/
  __main__.py    CLI entry point (argparse)
  analyzer.py    Known DB lookup + Gemini fallback analysis
  estimator.py   Build cost, break-even, ROI calculations
  reporter.py    Rich terminal output with colored panels
data/
  replacements.yml   Pre-seeded replacement patterns
```

## Tech Stack

| Component | Choice | Why |
|---|---|---|
| LLM | Gemini 2.0 Flash | Free tier, fast, structured JSON output |
| Terminal UI | Rich | Tables, panels, colored output |
| Data | YAML | Human-readable, easy to contribute |
| Language | Python 3.10+ | Fastest to prototype |

## Contributing

Know a SaaS tool that's easily replaceable? Add it to `data/replacements.yml` and submit a PR. The more data we have, the better the estimates.

---

Built by [Sarthak Goel](https://sarthakgoel.cv) -- replaced a Rs.60K/mo call-analytics SaaS and saved 94%. This tool helps you find your 94%.
