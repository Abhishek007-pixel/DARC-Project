# DARC — Disaster Autonomous Response Coordinator

A scalable 7-agent AI system to automatically coordinate disaster response using:

- **Neuro-SAN** — Cognizant AI Lab's multi-agent AI framework for intelligent orchestration
- **Google Gemini** — LLM backbone for all 7 agents (free tier)
- **Open-Meteo** — Live weather data (no API key required)
- **OpenStreetMap Nominatim** — Real-time geocoding (no API key required)
- **Pure Python** — Deterministic NDMA-based impact calculations

Transforms a 6-hour manual disaster response process into a **2-minute automated pipeline**.

---

## ⚙️ Getting Started

### 1) Clone this repo

```bash
git clone https://github.com/your-username/DARC-Project.git
cd DARC-Project
```

### 2) Python environment

```bash
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # Linux/macOS
pip install -r requirements.txt
```

### 3) Environment configuration

```bash
cp .env.example .env
```

Edit `.env` and add your Gemini API key (free at [aistudio.google.com](https://aistudio.google.com)):

```
GOOGLE_API_KEY=your_gemini_api_key_here
AGENT_MANIFEST_FILE=registries/manifest.hocon
```

---

## ✨ What it does

**Input:** A plain-text disaster description
```
Flood in Guwahati, Assam
```

**Output:** A complete disaster response package in under 2 minutes including:

- Severity classification and activation tier (DDMA / SDMA / NDMA)
- Live weather conditions and geographic risk profile
- Affected population estimates and resource requirements
- Time-phased NDMA-compliant action plan
- 3 ready-to-send communications (Public / NGO / Government)
- Quality score /60 with deployment recommendation

---

## 🗂 Repo Layout

```
DARC-Project/
├── .env.example                  # Environment configuration template
├── coded_tools/                  # Custom CodedTools for agents
│   └── darc/
│       ├── weather_tool.py       # Live weather via Open-Meteo API
│       ├── geocoding_tool.py     # Location context via OpenStreetMap
│       └── severity_calculator_tool.py  # NDMA-based impact calculations
├── registries/                   # Neuro-SAN agent definitions (HOCON)
│   ├── manifest.hocon            # Registry of served agent networks
│   └── darc.hocon                # 7 agents + 3 coded tools definition
├── tests/
│   └── test_tools.py             # Unit tests for all 3 CodedTools
├── docs/
│   ├── architecture.md           # System architecture and agent diagram
│   └── summary.md                # Project summary
├── start_server.bat              # One-click server start (Windows)
├── start_client.bat              # One-click client start (Windows)
├── requirements.txt
└── README.md
```

---

## 🧠 Architecture

```
User Input: "Flood in Guwahati, Assam"
         │
         ▼
┌─────────────────────┐
│  DARC COORDINATOR   │  ← Agent 1 — Orchestrator
└─────────────────────┘
         │
    ┌────┴────┬──────────┬──────────┬──────────┬──────────┐
    ▼         ▼          ▼          ▼          ▼          ▼
┌───────┐ ┌───────┐  ┌───────┐  ┌───────┐  ┌───────┐  ┌───────┐
│Alert  │ │Sit.   │  │Impact │  │Resp.  │  │Comms  │  │Eval.  │
│Valida-│ │Analyst│  │Estima-│  │Planner│  │Officer│  │(QA)   │
│  tor  │ │       │  │  tor  │  │       │  │       │  │       │
└───────┘ └───┬───┘  └───┬───┘  └───────┘  └───────┘  └───────┘
Agent 2       │ Agent 3  │ Agent 4   Agent 5   Agent 6   Agent 7
              │          │
         ┌────┴────┐  ┌──┴──────────────┐
         │ Weather │  │ Severity        │
         │  Tool   │  │ Calculator Tool │
         └─────────┘  └─────────────────┘
         ┌─────────┐
         │Geocoding│
         │  Tool   │
         └─────────┘
```

### Key Components

**Neuro-SAN AI Agents** (`registries/darc.hocon`) — 7 specialized agents:

| # | Agent | Role |
|---|-------|------|
| 1 | `darc_coordinator` | Orchestrates pipeline, compiles final report |
| 2 | `alert_validator` | Classifies disaster type, severity, activation tier |
| 3 | `situation_analyst` | Fetches live weather + geographic context |
| 4 | `impact_estimator` | Calculates affected population + resource needs |
| 5 | `response_planner` | Creates time-phased NDMA-compliant action plan |
| 6 | `communications_officer` | Drafts 3 audience-specific messages |
| 7 | `response_evaluator` | Scores response quality /60 (QA gate) |

**Coded Tools** (`coded_tools/darc/`) — 3 Python tools:

| Tool | API | Purpose |
|------|-----|---------|
| `WeatherTool` | Open-Meteo (free) | Live weather + 6h forecast trend |
| `GeocodingTool` | OpenStreetMap (free) | Coordinates, area type, risk profile |
| `SeverityCalculatorTool` | None (pure Python) | NDMA-based population + resource math |

---

## 🛠️ Customizing AI Agents

All agents are defined in `registries/darc.hocon` using Neuro-SAN's HOCON format.

### Changing the LLM model

```hocon
"llm_config": {
    "model_name": "gemini-2.5-flash",
    "temperature": 1.0
}
```

### Changing agent instructions

Each agent has an `"instructions"` field — edit it to change behavior, tone, or output format. Example for the evaluator:

```hocon
"instructions": """
Score each dimension out of 10.
Be strict — only award 9-10 for exceptional responses.
"""
```

### Adding a new agent

Add a new entry to the `"tools"` array in `darc.hocon` and reference it from the coordinator's tool list.

---

## 🚀 Running

### Start the Neuro-SAN server (Terminal 1)

```powershell
.\start_server.bat
```

Or manually:
```powershell
$env:PYTHONPATH = (Get-Location).Path
$env:AGENT_MANIFEST_FILE = "registries/manifest.hocon"
$env:AGENT_TOOL_PATH = (Get-Location).Path
$env:GOOGLE_API_KEY = "your_key"
python -m neuro_san.service.main_loop.server_main_loop --http_port 30011
```

### Start the client (Terminal 2)

```powershell
.\start_client.bat
```

Or manually:
```powershell
$env:PYTHONPATH = (Get-Location).Path
$env:GOOGLE_API_KEY = "your_key"
python -m neuro_san.client.agent_cli --agent darc --http --host localhost --port 30011
```

### Example queries

```
Flood in Guwahati, Assam
Earthquake magnitude 6.5 in Manipur
Cyclone approaching Odisha coast
Landslide in Wayanad, Kerala
Drought emergency in Marathwada, Maharashtra
```

---

## 🧪 Tests

Run unit tests for all 3 CodedTools (no server needed):

```bash
python tests/test_tools.py
```

Expected output:
```
✅ SeverityCalculatorTool PASSED
✅ WeatherTool PASSED
✅ GeocodingTool PASSED
✅ All tests completed.
```

---

## 🔐 Environment Configuration

Copy `.env.example` to `.env` and configure:

```env
GOOGLE_API_KEY=your_gemini_api_key_here
AGENT_MANIFEST_FILE=registries/manifest.hocon
```

> In production, use proper environment variables instead of `.env` files.

---

## 🧰 Tech Stack

| Component | Technology | Cost |
|-----------|-----------|------|
| Agent framework | Neuro-SAN (Apache-2.0) | Free |
| LLM | Google Gemini 2.5 Flash | Free tier |
| Weather data | Open-Meteo API | Free (no key) |
| Geocoding | OpenStreetMap Nominatim | Free (no key) |
| Language | Python 3.11+ | Free |

---

## 📝 Notes

**Neuro-SAN Agents** — All orchestration logic lives in `registries/darc.hocon`. You can change agent behavior, LLM models, and instructions without touching Python code.

**Rate Limits** — Free tier Gemini has 5-20 RPM depending on model. With 7 agents, a full pipeline run takes 2-5 minutes on free tier. Use a paid key for faster responses.

**Live Data** — Weather and geocoding use real APIs with no key required. Every query returns actual current conditions for the location.

**NDMA Compliance** — Resource calculations are based on India's National Disaster Management Authority historical data. Estimates carry ±30% variance as noted in outputs.

---

## 🏆 Hackathon

**Theme:** Disaster Management Systems — AI for Social Good

**Event:** Neuro-SAN Agentic AI Hackathon — Cognizant AI Lab × IIIT Guwahati
