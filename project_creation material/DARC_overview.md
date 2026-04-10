# DARC — Disaster Autonomous Response Coordinator
### Agentic AI Hackathon | Cognizant AI Lab × IIIT Guwahati

---

## The Problem

Every time a disaster hits India — a flood in Assam, an earthquake in Manipur, a cyclone making landfall in Odisha — a race against time begins. The first 6 hours are the most critical. Lives saved or lost in a disaster are almost entirely determined by what happens in that window.

But here is what those 6 hours actually look like inside a district or state emergency operations centre today:

A handful of trained officials try to simultaneously answer questions that each normally take 30–60 minutes to resolve:

- **What exactly happened, and how bad is it?** Is this a district-level event or does it need state/national escalation?
- **What are conditions on the ground right now?** Is it still raining? Are roads accessible? Are conditions going to worsen?
- **How many people are affected?** How many need evacuation, food, shelter, medical attention?
- **What resources do we need and where do they go?** How many NDRF teams, relief camps, medical teams, boats?
- **Who does what, in what order?** Which agency moves first? Who is the incident commander?
- **What do we tell the public?** What do we tell NGOs? What do we send up the chain to the state government?
- **Is this plan actually correct before we send it?** Have we missed anything critical?

All of this is done manually, under extreme stress, by people who are simultaneously receiving phone calls, managing field teams, and watching the situation evolve in real time. It takes **hours**. India averages over **1,000 disaster-related deaths per year from floods alone** — and the bottleneck is almost always those first few hours of figuring out what is happening and what to do.

---

## What DARC Does

DARC is not a chatbot that answers questions about disasters. It is a system that **acts**.

Type a disaster scenario — *"Flood in Guwahati, Assam"* or *"Earthquake magnitude 6.2 in Imphal, Manipur"* — and DARC produces a complete, ready-to-use response package in **under 2 minutes**:

| Output | What It Contains |
|--------|-----------------|
| **Alert Validation** | Disaster type, severity level, activation tier (District/State/National NDMA) |
| **Situation Report** | Live weather at the disaster site, geographic context, accessibility assessment |
| **Impact Assessment** | Estimated affected population, displaced persons, casualty range, full resource list |
| **Response Action Plan** | Time-phased actions (0–2hr / 2–12hr / 12–72hr / Recovery) with agencies and quantities |
| **Public Communication** | Simple, plain-language advisory with safety instructions and helpline numbers |
| **NGO Coordination Notice** | Specific resource gaps, asks, coordination points |
| **Government Inter-Agency Memo** | Formal memo with situation summary, resources activated, escalation request |
| **Quality Scorecard** | Evaluation score /60 across 6 dimensions — nothing leaves without QA sign-off |

The entire pipeline is powered by **7 specialized AI agents** working in parallel, each with a distinct job, using real live data from external APIs.

---

## How It Works — The 7-Agent Pipeline

```
You type: "Cyclone Biparjoy makes landfall near Porbandar, Gujarat"
                              │
                              ▼
              ┌───────────────────────────┐
              │     DARC COORDINATOR      │  Agent 1
              │   (Front Man / Router)    │  Receives input, orchestrates all agents
              └───────────┬───────────────┘
                          │
       ┌──────────────────┼──────────────────────────────────┐
       ▼                  ▼                ▼                  ▼
 ┌──────────┐      ┌──────────┐    ┌──────────┐       ┌──────────┐
 │  ALERT   │      │SITUATION │    │  IMPACT  │       │ RESPONSE │
 │VALIDATOR │      │ ANALYST  │    │ESTIMATOR │       │ PLANNER  │
 │          │      │          │    │          │       │          │
 │ Agent 2  │      │ Agent 3  │    │ Agent 4  │       │ Agent 5  │
 └──────────┘      └────┬─────┘    └────┬─────┘       └──────────┘
                        │               │
                  ┌─────┴──────┐  ┌─────┴──────────┐
                  │  Weather   │  │   Severity     │
                  │   Tool     │  │  Calculator    │
                  │(Open-Meteo)│  │    Tool        │
                  └────────────┘  └────────────────┘
                  ┌─────────────┐
                  │  Geocoding  │
                  │    Tool     │
                  │   (OSM)     │
                  └─────────────┘

       ▼                                              ▼
 ┌──────────┐                                  ┌──────────┐
 │  COMMS   │                                  │EVALUATOR │
 │ OFFICER  │                                  │          │
 │          │                                  │ Agent 7  │
 │ Agent 6  │                                  │(QA Gate) │
 └──────────┘                                  └──────────┘
       │                                              │
       ▼                                              ▼
3 communication drafts                     Score /60 + deployment
(Public / NGO / Govt)                      recommendation
```

### Agent Breakdown

| # | Agent | What It Does | Key Output |
|---|-------|-------------|------------|
| 1 | **DARC Coordinator** | Entry point — receives the disaster description, routes work to all 6 sub-agents, compiles final report | Orchestrated final response |
| 2 | **Alert Validator** | Classifies disaster type, severity, activation tier (District/State/National), sets response priority | Validated alert with NDMA tier |
| 3 | **Situation Analyst** | Calls WeatherTool and GeocodingTool, synthesizes live data into situational picture | Weather + geographic briefing |
| 4 | **Impact Estimator** | Calls SeverityCalculatorTool, quantifies affected population and resource needs | Numbers: people, teams, supplies |
| 5 | **Response Planner** | Creates time-phased NDMA-aligned action plan with agencies, quantities, priorities | 4-phase response plan |
| 6 | **Communications Officer** | Drafts 3 audience-specific communications simultaneously | Public advisory, NGO notice, Govt memo |
| 7 | **Response Evaluator** | Scores the entire response across 6 quality dimensions before delivery | Scorecard /60 + approve/hold |

---

## The Three Coded Tools

Agents alone cannot fetch real-world data or do precise calculations — that is what the CodedTools are for. These are Python classes that agents call as functions.

### Tool 1 — WeatherTool
- **Purpose**: Fetch live weather at the disaster location
- **API**: Open-Meteo (`https://api.open-meteo.com`) — completely free, no API key
- **Returns**: Temperature, current rainfall (mm/hr), wind speed (km/h), wind gusts, humidity, cloud cover, weather condition (plain text), 6-hour rainfall forecast, disaster relevance assessment
- **Disaster relevance**: Automatically flags if wind speeds are dangerous for helicopter operations, or if active rainfall makes road flooding likely

### Tool 2 — GeocodingTool
- **Purpose**: Convert a location name into coordinates and geographic context
- **API**: OpenStreetMap Nominatim (`https://nominatim.openstreetmap.org`) — free, no key
- **Returns**: Coordinates, state/district/city breakdown, area type (Urban/Rural/Coastal/Mountainous/Flood-prone plains), accessibility estimate, population range, regional disaster risk profile
- **India-aware**: Has built-in risk profiles for known high-risk zones (Assam floods, NE seismic zone, Bay of Bengal cyclone corridor, Western Ghats landslides)

### Tool 3 — SeverityCalculatorTool
- **Purpose**: Calculate affected population and resource requirements deterministically
- **API**: None — pure Python calculations
- **Based on**: NDMA India historical disaster data, Census of India 2011 population density averages, standard emergency management resource formulas
- **Returns**: Affected population estimate, displaced persons, casualty range, NDRF teams needed, relief camps (with capacity), medical teams, boats/helicopters if applicable, 7-day food and water quantities, estimated relief cost in INR Crore

---

## Tech Stack — Complete Picture

### Core Framework
| Component | What It Is | Why Used |
|-----------|-----------|----------|
| **Neuro SAN** (`neuro-san`) | Multi-agent orchestration framework by Cognizant AI Lab | Hackathon requirement; provides the HOCON config system, AAOSA protocol, CodedTool interface, server/client infrastructure |
| **HOCON** | Configuration format (JSON with comments) | All 7 agents and 3 tools are defined declaratively in `registries/darc.hocon` — no orchestration code needed |
| **AAOSA Protocol** | Adaptive Agent-Oriented Software Architecture | Agents autonomously decide how to delegate tasks; enables decentralized routing without a central controller |

### Language Model
| Component | What It Is | Why Used |
|-----------|-----------|----------|
| **Google Gemini 2.0 Flash** | LLM powering all 7 agents | Free tier: 1,500 requests/day, no credit card required; good instruction-following for structured outputs; set via `GOOGLE_API_KEY` environment variable |

### External APIs (all free, no sign-up)
| API | What It Provides | Endpoint |
|-----|-----------------|---------|
| **Open-Meteo** | Live weather data | `https://api.open-meteo.com/v1/forecast` |
| **Open-Meteo Geocoding** | Coordinates from place names (for weather) | `https://geocoding-api.open-meteo.com/v1/search` |
| **OpenStreetMap Nominatim** | Full geocoding + address components | `https://nominatim.openstreetmap.org/search` |

### Python Libraries
| Library | Purpose |
|---------|---------|
| `neuro-san` | Core framework — server, client, CodedTool base class |
| `requests` | HTTP calls to Open-Meteo and Nominatim APIs |
| `geopy` | Geographic calculations (backup/utility) |
| `python-dotenv` | Load `GOOGLE_API_KEY` from `.env` file |
| `asyncio` | Standard library — CodedTools use `async def async_invoke` |
| `math` | Standard library — used in SeverityCalculatorTool calculations |

### Infrastructure
| Component | Detail |
|-----------|--------|
| **Server** | `python -m neuro_san.service.main_loop.server_main_loop` on port 30011 |
| **Client** | `python -m neuro_san.client.agent_cli` or NSFlow web UI at `localhost:4173` |
| **Python version** | 3.11 or 3.12 recommended |
| **Environment** | Standard Python virtualenv |

---

## Project File Structure

```
darc/
├── registries/
│   ├── manifest.hocon          ← Registers DARC with Neuro SAN server
│   └── darc.hocon              ← All 7 agents + 3 tools defined here
│
├── coded_tools/
│   ├── __init__.py
│   └── darc/
│       ├── __init__.py
│       ├── weather_tool.py     ← Calls Open-Meteo API
│       ├── geocoding_tool.py   ← Calls OpenStreetMap Nominatim
│       └── severity_calculator_tool.py  ← Pure Python calculations
│
├── docs/
│   ├── architecture.md
│   └── summary.md
│
├── tests/
│   └── test_tools.py          ← Standalone tool tests
│
├── requirements.txt
├── .env.example
└── README.md
```

---

## Data Flow for a Single Query

```
INPUT: "Flood in Guwahati, Assam"

Step 1 — Alert Validator
  → Classifies as: Flood | STATE level | Tier 2 (SDMA activation) | P2-HIGH

Step 2 — Situation Analyst
  → Calls WeatherTool("Guwahati")
     ← Returns: 32°C, 18mm/hr rainfall, 45 km/h wind, "Violent rain showers"
                6hr forecast: +28mm more rain → WORSENING
  → Calls GeocodingTool("Guwahati")
     ← Returns: Flood-prone plains (Brahmaputra basin), Urban, High density
                Accessibility: MODERATE-DIFFICULT

Step 3 — Impact Estimator
  → Calls SeverityCalculatorTool(flood, state, urban, high)
     ← Returns: ~937,500 affected, ~328,125 displaced
                NDRF teams: 5, Relief camps: 66, Medical teams: 38
                Food packets (7 days): 6.8M, Water (7 days): 34.4M litres
                Estimated cost: ₹164 Crore

Step 4 — Response Planner
  → Produces 4-phase action plan (0–2hr, 2–12hr, 12–72hr, Recovery)
  → Assigns agencies: District Collector, SDRF, NDRF, Army Engineers

Step 5 — Communications Officer
  → Drafts Public Advisory (simple language, safety steps, helpline 1078)
  → Drafts NGO Notice (specific gaps, coordination points)
  → Drafts Government Memo (formal, resource summary, escalation request)

Step 6 — Response Evaluator
  → Scores: Completeness 9/10, Specificity 8/10, Time-sensitivity 9/10
             Resource Accuracy 8/10, Communication Quality 9/10, NDMA Compliance 9/10
  → TOTAL: 52/60 — GOOD
  → RECOMMENDATION: APPROVE WITH NOTES

OUTPUT: Complete compiled report, ready to act on
TOTAL TIME: ~90 seconds
```

---

## What the Evaluation Loop Does (Why It Matters)

Agent 7 — the Response Evaluator — is not just a summary agent. It is a **quality gate**. Before the final report is delivered, this agent:

- Scores the response across **6 dimensions** (each /10, total /60)
- Runs a **mandatory checklist** (NDRF activation, EOC activation, helpline numbers, escalation triggers, inter-agency coordination, specific quantities, realistic timeline)
- Issues a **deployment recommendation**: APPROVE / APPROVE WITH NOTES / HOLD FOR REVISION
- Identifies **specific gaps** in the response

The hackathon rules explicitly list evaluation loops as a required demonstration. Most submissions will skip this. DARC makes it a hard gate — nothing leaves the system without a score.

---

## Why This Approach Wins

| Feature | Most Hackathon Submissions | DARC |
|---------|--------------------------|------|
| Number of agents | 2–3 | 7 |
| External API calls | 0 | 3 (weather + 2 geocoding endpoints) |
| Evaluation loop | No | Yes — Agent 7 scores /60 |
| Communication outputs | 1 generic message | 3 audience-specific drafts |
| Real-world data | Simulated | Live (current weather, real coordinates) |
| Neuro SAN features used | Front man + 1 sub-agent | AAOSA, CodedTools, evaluation loop, real APIs |
| India-specific | Generic | NDMA/NDRF/SDRF framework, India geography |

---

## Hackathon Alignment

| Requirement | How DARC Meets It |
|-------------|------------------|
| Multi-agent orchestration | 7 agents with distinct roles, hierarchical routing |
| Tool-using agents | 3 CodedTools with real Python + real API calls |
| Reasoning workflows | Each agent has domain-specific reasoning in instructions |
| Real-world problem solving | India disaster management — 1,000+ deaths/year problem |
| AAOSA protocol | Used for agent delegation throughout |
| Evaluation loops | Agent 7 explicitly implements this requirement |
| Hackathon theme | Disaster management systems (listed theme) |

---

## Cost Breakdown

| Resource | Cost |
|----------|------|
| Neuro SAN framework | ₹0 (Apache-2.0 open source) |
| Google Gemini 2.0 Flash | ₹0 (free tier: 1,500 req/day) |
| Open-Meteo weather API | ₹0 (free, no key) |
| OpenStreetMap Nominatim | ₹0 (free, no key) |
| Hosting (local dev) | ₹0 |
| **Total** | **₹0** |

---

## Sample Output Snapshot

```
════════════════════════════════════════════════════════════
DARC FINAL RESPONSE — Flood, Guwahati, Assam
════════════════════════════════════════════════════════════

SEVERITY: STATE LEVEL | Tier 2 SDMA Activation | P2-HIGH

SITUATION: Active heavy rainfall (18mm/hr). Conditions WORSENING.
           Brahmaputra basin flood plains. MODERATE-DIFFICULT accessibility.

IMPACT: ~937,500 affected | ~328,125 displaced | 33–132 potential casualties
        Resources needed: 5 NDRF teams, 66 relief camps, 38 medical teams

RESPONSE PLAN:
  0–2 HRS:  Activate SDRF Battalion 2. Open 15 relief camps (Kamrup).
            Deploy 3 NDRF teams to Dispur, Jalukbari, Guwahati City.
  2–12 HRS: Requisition 45 rescue boats. Army Engineers to NH-27.
  ...

PUBLIC MESSAGE: "FLOOD ALERT — Guwahati, Assam. Move to higher ground
immediately. Do NOT attempt to cross flooded roads. Relief camps open at..."

QUALITY SCORE: 52/60 — GOOD ✅
RECOMMENDATION: APPROVE WITH NOTES
════════════════════════════════════════════════════════════
```

---

*DARC — Built for the Agentic AI Hackathon, Cognizant AI Lab × IIIT Guwahati*
*Framework: Neuro SAN | LLM: Google Gemini 2.0 Flash | APIs: Open-Meteo, OpenStreetMap*
