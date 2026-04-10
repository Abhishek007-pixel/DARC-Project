# DARC — Disaster Autonomous Response Coordinator

A 7-agent AI system built on Neuro SAN that automates disaster response coordination for India.

## Quick Start

### Linux / macOS

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt

export GOOGLE_API_KEY="your_key"
export AGENT_MANIFEST_FILE="registries/manifest.hocon"
export PYTHONPATH="$(pwd)"

python -m neuro_san.service.main_loop.server_main_loop \
    --manifest_file registries/manifest.hocon --port 30011
```

In a second terminal:

```bash
export PYTHONPATH="$(pwd)"
python -m neuro_san.client.agent_cli --agent darc --connection localhost:30011
```

### Windows (PowerShell)

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt

$env:GOOGLE_API_KEY = "your_key"
$env:AGENT_MANIFEST_FILE = "registries/manifest.hocon"
$env:PYTHONPATH = (Get-Location).Path

python -m neuro_san.service.main_loop.server_main_loop `
    --manifest_file registries/manifest.hocon --port 30011
```

Second terminal (after `Activate.ps1` and same env vars for `PYTHONPATH`):

```powershell
python -m neuro_san.client.agent_cli --agent darc --connection localhost:30011
```

Get a free Gemini API key at [Google AI Studio](https://aistudio.google.com/).

Example query: `Flood in Guwahati, Assam`

## What It Does

DARC routes a disaster description through 7 specialized agents, producing a complete
response package including severity classification, live weather data, impact estimates,
action plan, 3 communication drafts, and a quality score — all in under 2 minutes.

## Agents

1. **DARC Coordinator** — Orchestrates the entire pipeline
2. **Alert Validator** — Classifies severity and activation tier
3. **Situation Analyst** — Fetches live weather + geographic data
4. **Impact Estimator** — Calculates affected population and resource needs
5. **Response Planner** — Creates time-sequenced action plan
6. **Communications Officer** — Drafts public/NGO/government messages
7. **Response Evaluator** — Scores response quality /60 before delivery

## Built With

- [Neuro SAN](https://github.com/cognizant-ai-lab/neuro-san) — Multi-agent framework
- Google Gemini 2.0 Flash — LLM (free tier)
- [Open-Meteo](https://open-meteo.com) — Live weather data
- [OpenStreetMap Nominatim](https://nominatim.openstreetmap.org) — Geocoding

## Tests

```bash
python tests/test_tools.py
```
