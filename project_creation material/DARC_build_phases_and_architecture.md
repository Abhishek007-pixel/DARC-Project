# DARC — Phased Build Plan & File / Folder Architecture

This document breaks **Disaster Autonomous Response Coordinator (DARC)** into build phases you can execute in order, and documents the **target repository layout** with a short rationale for each path. It aligns with `DARC_overview.md` and `DARC_cursor_prompt (1).md` (Neuro SAN, 7 agents, 3 CodedTools).

---

## Part A — Phased build plan

Each phase has a **goal**, **deliverables**, and **exit criteria** so you know when to move on.

### Phase 1 — Project skeleton and environment

**Goal:** A runnable Python project root that Neuro SAN can import from, with secrets and dependencies defined.

**Deliverables**

- Create root folders: `registries/`, `coded_tools/darc/`, `tests/`, and documentation folder (`docs/` per build guide, or keep specs in existing `doc/` as in this repo).
- Add `requirements.txt` (`neuro-san`, `requests`, `geopy`, `python-dotenv`).
- Add `.env.example` with `GOOGLE_API_KEY` and `AGENT_MANIFEST_FILE=registries/manifest.hocon`.
- Add empty package markers: `coded_tools/__init__.py`, `coded_tools/darc/__init__.py`.
- Optional: stub `README.md` with quick start (can expand in Phase 5).

**Exit criteria**

- Virtual environment activates; `pip install -r requirements.txt` succeeds.
- `python -c "import neuro_san"` works.
- `GOOGLE_API_KEY` and `PYTHONPATH` (project root) are documented for your OS.

---

### Phase 2 — Three CodedTools (Python, no agents yet)

**Goal:** Deterministic and live-data tools work in isolation; agents can depend on them later.

**Deliverables**

- `coded_tools/darc/weather_tool.py` — Open-Meteo geocoding + forecast; implements `CodedTool.async_invoke`.
- `coded_tools/darc/geocoding_tool.py` — Nominatim geocoding + India-aware context.
- `coded_tools/darc/severity_calculator_tool.py` — Pure Python NDMA-style estimates (no network).

**Exit criteria**

- Each tool returns structured dicts (or clear error dicts) for sample inputs.
- Quick manual checks or `tests/test_tools.py` pass for at least `SeverityCalculatorTool` offline; weather/geocode pass when network is available.

---

### Phase 3 — Agent network configuration (HOCON)

**Goal:** Declare all seven agents and wire tools to the right agents without writing orchestration code.

**Deliverables**

- `registries/manifest.hocon` — Maps network name `darc` → `registries/darc.hocon`.
- `registries/darc.hocon` — `llm_config`, full `tools` array: **first entry** = `darc_coordinator` (front man), then sub-agents, then three coded tools with `class` paths matching Phase 2 modules.

**Exit criteria**

- HOCON parses (no syntax errors); server loads manifest and registers the `darc` network.
- `class` values exactly match `coded_tools.darc.<module>.<ClassName>`.

---

### Phase 4 — Server, client, and end-to-end dry run

**Goal:** One full pipeline run from disaster string to compiled report + evaluator score.

**Deliverables**

- Run Neuro SAN server with `--manifest_file registries/manifest.hocon` and chosen port (e.g. 30011).
- Run CLI client (`agent_cli`) against `darc` on `localhost`.
- Execute at least one scenario from the prompt (e.g. “Flood in Guwahati, Assam”) and confirm all agent stages and tools participate.

**Exit criteria**

- Coordinator invokes the six sub-agents in the intended order (per instructions).
- Situation analyst calls both Weather and Geocoding tools; impact estimator calls SeverityCalculator; evaluator produces a /60 scorecard.

---

### Phase 5 — Quality, tests, and documentation hardening

**Goal:** Repo is demo-ready and maintainable for the hackathon / handoff.

**Deliverables**

- Finish or refine `tests/test_tools.py` (pytest or `__main__` runner).
- Add or polish `docs/architecture.md` and `docs/summary.md` (or equivalent under `doc/` if you standardize on one docs folder).
- README: prerequisites, Windows vs Unix env vars, troubleshooting table (from cursor prompt).
- Optional: retries/timeouts for external APIs, logging.

**Exit criteria**

- New contributor can follow README from cold clone to a successful query.
- Known failure modes (missing key, wrong `PYTHONPATH`, model name) are documented.

---

### Phase dependency summary

| Phase | Depends on | Blocks |
|-------|------------|--------|
| 1 | — | 2, 3 |
| 2 | 1 | 3, 4 |
| 3 | 1, 2 | 4 |
| 4 | 3 | 5 |
| 5 | 4 | — |

---

## Part B — File and folder architecture (annotated tree)

Below is the **canonical target layout** from the project spec. Comments explain **why** each item exists (not full implementation).

> **Note:** This repository currently keeps planning markdown under `doc/`. The build guide also references a `docs/` folder inside the future app root for `architecture.md` / `summary.md` — use either consistently when you add those files next to `registries/` and `coded_tools/`.

```
darc/                                    # Project root — PYTHONPATH must include this directory
│
├── README.md                            # Why: Onboarding, quick start, agent list, links; first file reviewers open.
│
├── requirements.txt                     # Why: Pins Neuro SAN stack + HTTP/geo/dotenv; reproducible installs for CI and teammates.
│
├── .env.example                         # Why: Documents required secrets (GOOGLE_API_KEY) and AGENT_MANIFEST_FILE without committing real keys.
│
├── .env                                 # Why: Local-only secrets (gitignored); loaded at runtime for Gemini and manifest path.
│
├── registries/                          # Why: Neuro SAN discovers agent networks from here; keeps orchestration declarative.
│   │
│   ├── manifest.hocon                   # Why: Single index of all networks; server uses AGENT_MANIFEST_FILE to find this file.
│   │
│   └── darc.hocon                       # Why: Defines all 7 agents + 3 tools, LLM defaults, and AAOSA tool graph; heart of the system.
│
├── coded_tools/                         # Why: Python package root so HOCON `class` strings resolve (e.g. coded_tools.darc.*).
│   │
│   ├── __init__.py                      # Why: Makes `coded_tools` a proper package for imports and framework discovery.
│   │
│   └── darc/                            # Why: Namespace for DARC-specific tools only; avoids colliding with other networks later.
│       │
│       ├── __init__.py                  # Why: Package marker for `coded_tools.darc` submodule.
│       │
│       ├── weather_tool.py              # Why: Live weather + short forecast from Open-Meteo; grounds Situation Analyst in real conditions.
│       │
│       ├── geocoding_tool.py            # Why: Coordinates + India-relevant area/accessibility context via Nominatim; feeds analyst + impact logic.
│       │
│       └── severity_calculator_tool.py  # Why: Deterministic population/resource math; gives reproducible numbers the LLM must not invent.
│
├── tests/                               # Why: Fast feedback without full agent runs; especially important for API-flaky tools.
│   │
│   └── test_tools.py                    # Why: Async/smoke tests for the three CodedTools; catches regressions before HOCON changes.
│
└── docs/                                # Why: Human-facing architecture and summary for judges / operators (optional folder name: see note above).
    │
    ├── architecture.md                  # Why: Diagrams and tables explaining the 7-agent pipeline and evaluation loop.
    │
    └── summary.md                       # Why: Short problem/solution/impact narrative for non-technical stakeholders.
```

### BOILERPLATE — minimal file stubs (placeholders only)

Use these as **empty shells** when scaffolding; replace body with full content from `DARC_cursor_prompt (1).md`.

**`coded_tools/__init__.py`**

```python
# Required: marks coded_tools as a Python package for Neuro SAN class paths.
```

**`coded_tools/darc/__init__.py`**

```python
# Required: marks coded_tools.darc as a package; tools live in sibling modules.
```

**`registries/manifest.hocon`** (structure only — fill paths as in prompt)

```hocon
# Registers the DARC network with Neuro SAN. Key "darc" must match CLI --agent darc.
{
    "manifest": {
        "darc": "registries/darc.hocon"
    }
}
```

**`registries/darc.hocon`**

```hocon
# BOILERPLATE: Full content is large — copy from DARC_cursor_prompt (1).md Section 5.
# Must include: llm_config, tools[] with darc_coordinator FIRST, then 6 agents, then 3 coded tools with "class" paths.
{
    "llm_config": { "model_name": "gemini/gemini-2.0-flash" },
    "tools": [
        # ... darc_coordinator, alert_validator, situation_analyst, impact_estimator,
        # ... response_planner, communications_officer, response_evaluator,
        # ... WeatherTool, GeocodingTool, SeverityCalculatorTool
    ]
}
```

**`tests/test_tools.py`** (skeleton)

```python
# Why: Validates CodedTools without starting the full agent server.
import asyncio
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


async def run_all():
    # from coded_tools.darc.weather_tool import WeatherTool
    # tool = WeatherTool()
    # print(await tool.async_invoke({"location_name": "Guwahati"}, {}))
    raise SystemExit("Implement tests from DARC_cursor_prompt (1).md Section 12.")


if __name__ == "__main__":
    asyncio.run(run_all())
```

---

## Quick reference — which file answers which concern?

| Concern | Primary files |
|---------|----------------|
| Entry agent (orchestrator) | `darc.hocon` → `darc_coordinator` |
| Live weather | `weather_tool.py` + Situation Analyst in `darc.hocon` |
| Geography / accessibility | `geocoding_tool.py` + Situation Analyst |
| Impact numbers | `severity_calculator_tool.py` + Impact Estimator |
| QA / hackathon evaluation loop | `response_evaluator` in `darc.hocon` |
| Registering the app with the server | `manifest.hocon` + env `AGENT_MANIFEST_FILE` |

---

*Derived from DARC overview and Cursor build prompt. Adjust phase granularity if pairing (e.g. merge Phases 2–3 for a two-person split: “Tools” vs “HOCON + Run”).*
