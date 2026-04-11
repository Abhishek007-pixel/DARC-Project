# DARC — Disaster Autonomous Response Coordinator

A 7-agent AI system built on Neuro-SAN that automates disaster response coordination for India.
Transforms a 6-hour manual process into a 2-minute automated pipeline.

## Project Structure

```
DARC-Project/
├── coded_tools/darc/
│   ├── weather_tool.py          # Live weather via Open-Meteo API
│   ├── geocoding_tool.py        # Location context via OpenStreetMap
│   └── severity_calculator_tool.py  # NDMA-based impact calculations
├── registries/
│   ├── manifest.hocon           # Neuro-SAN agent network registry
│   └── darc.hocon               # 7 agents + 3 coded tools definition
├── tests/
│   └── test_tools.py            # Tool unit tests
├── docs/
│   ├── architecture.md          # System architecture
│   └── summary.md               # Project summary
├── start_server.bat             # One-click server start (Windows)
├── start_client.bat             # One-click client start (Windows)
├── requirements.txt
└── .env.example
```

## Agents

| # | Agent | Role |
|---|-------|------|
| 1 | DARC Coordinator | Orchestrator — routes and compiles final report |
| 2 | Alert Validator | Classifies disaster type, severity, activation tier |
| 3 | Situation Analyst | Fetches live weather + geographic context |
| 4 | Impact Estimator | Calculates affected population + resource needs |
| 5 | Response Planner | Creates time-phased NDMA-compliant action plan |
| 6 | Communications Officer | Drafts 3 audience-specific messages |
| 7 | Response Evaluator | Scores response quality /60 (QA gate) |

## Coded Tools

| Tool | API | Purpose |
|------|-----|---------|
| WeatherTool | Open-Meteo (free) | Live weather conditions + 6h forecast |
| GeocodingTool | OpenStreetMap Nominatim (free) | Coordinates + area type + risk profile |
| SeverityCalculatorTool | None (pure Python) | NDMA-based population + resource math |

## Quick Start

### Prerequisites
- Python 3.11+
- Google Gemini API key (free at [aistudio.google.com](https://aistudio.google.com))

### Setup

```bash
python -m venv venv
venv\Scripts\activate        # Windows
pip install -r requirements.txt
```

Copy `.env.example` to `.env` and add your Gemini API key:
```
GOOGLE_API_KEY=your_key_here
AGENT_MANIFEST_FILE=registries/manifest.hocon
```

### Run

Terminal 1 (server):
```powershell
.\start_server.bat
```

Terminal 2 (client):
```powershell
.\start_client.bat
```

### Example Queries
```
Flood in Guwahati, Assam
Earthquake magnitude 6.5 in Manipur
Cyclone approaching Odisha coast
Landslide in Wayanad, Kerala
```

### Run Tests
```bash
python tests/test_tools.py
```

## Tech Stack

| Component | Technology | Cost |
|-----------|-----------|------|
| Agent framework | Neuro-SAN | Free (Apache-2.0) |
| LLM | Google Gemini 2.5 Flash | Free tier |
| Weather data | Open-Meteo API | Free (no key) |
| Geocoding | OpenStreetMap Nominatim | Free (no key) |
| Language | Python 3.11+ | Free |

## Hackathon Theme
Disaster Management Systems — AI for Social Good
