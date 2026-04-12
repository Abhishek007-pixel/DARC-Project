# DARC Project — Comprehensive Analysis

## 1. What DARC Is & What It Solves

**DARC = Disaster Autonomous Response Coordinator**

> [!IMPORTANT]
> **Problem**: When a disaster hits India, the first 6 hours are critical. Officials manually classify severity, gather data, estimate impact, write response plans, and draft communications — all simultaneously under extreme stress. India averages 1,000+ disaster deaths/year from floods alone.

**DARC's Solution**: A **7-agent AI pipeline** built on Cognizant's Neuro-SAN framework that automates the entire initial response coordination — from raw disaster report to a complete, scored, ready-to-deploy response package **in under 2 minutes**.

### Input → Output
```
INPUT:  "Flood in Guwahati, Assam"

OUTPUT (in ~2 minutes):
├── Alert Validation (type, severity, NDMA tier)
├── Situation Analysis (live weather + geographic context)  
├── Impact Assessment (affected pop, resources needed)
├── Response Action Plan (4 time-phased stages)
├── 3 Communications (Public / NGO / Government)
└── Quality Score /60 (with deploy recommendation)
```

---

## 2. Architecture

### 7-Agent Pipeline

| # | Agent | Role | Uses Tools? |
|---|-------|------|-------------|
| 1 | `darc_coordinator` | **Front Man** — orchestrates all sub-agents, compiles final report | ✅ Uses sub-agents |
| 2 | `alert_validator` | Classifies disaster type, severity, activation tier | No (LLM reasoning) |
| 3 | `situation_analyst` | Gathers live situational data | ✅ WeatherTool, GeocodingTool |
| 4 | `impact_estimator` | Calculates population/resource impact | ✅ SeverityCalculatorTool |
| 5 | `response_planner` | Creates NDMA-compliant time-phased action plan | No (LLM reasoning) |
| 6 | `communications_officer` | Drafts 3 audience-specific communications | No (LLM reasoning) |
| 7 | `response_evaluator` | QA gate — scores response /60 before delivery | No (LLM reasoning) |

### 3 Coded Tools (Python)

| Tool | Data Source | Purpose |
|------|-----------|---------|
| `WeatherTool` | Open-Meteo API (free, no key) | Live weather + 6h forecast |
| `GeocodingTool` | OpenStreetMap Nominatim (free, no key) | Coordinates + geographic context |
| `SeverityCalculatorTool` | Pure Python (NDMA data) | Deterministic impact/resource math |

### Tech Stack
- **Framework**: Neuro-SAN (Apache-2.0, HOCON config)
- **LLM**: Google Gemini 2.5 Flash (free tier)
- **Total Cost**: ₹0

---

## 3. Hackathon Alignment

> [!NOTE]
> This project is for the **Neuro-SAN Agentic AI Hackathon** by Cognizant AI Lab × IIIT Guwahati. Submission deadline: April 12, 2026.

### Requirements Checklist

| Hackathon Requirement | DARC Coverage | Status |
|-----------------------|--------------|--------|
| Multi-agent orchestration | 7 agents, hierarchical routing | ✅ Strong |
| Tool-using agents | 3 CodedTools with real APIs | ✅ Strong |
| Reasoning workflows | Domain-specific instructions per agent | ✅ |
| Real-world problem solving | India disaster management (1,000+ deaths/yr) | ✅ Strong |
| AAOSA protocol | Used for delegation | ✅ |
| Evaluation loops | Agent 7 scores /60, mandatory checklist | ✅ Strong |
| Working prototype | Server + CLI client operational | ✅ |
| Source code repository | GitHub repo exists | ✅ |
| Architecture description | `docs/architecture.md` | ✅ |
| Demo video / live demo | **NOT YET** | ⚠️ Missing |
| Project summary (1-2 pages) | `docs/summary.md` | ✅ |

### Judging Criteria Alignment
The project hits all **6 hackathon themes** it targets: Disaster management systems + AI for social good + Multi-agent coordination. It demonstrates more Neuro-SAN features than typical submissions (7 agents vs typical 2-3, CodedTools with real APIs, evaluation loop).

---

## 4. Test Results

### Unit Tests — All 3 Passed ✅

```
✅ SeverityCalculatorTool PASSED
   └── Flood/State/Rural: 1,875,000 affected, 656,250 displaced, 10 NDRF teams
   └── Earthquake/District/Urban: 486,000 affected, 121,500 displaced, 3 NDRF teams

✅ WeatherTool PASSED  
   └── Guwahati: 24.0°C, 82% humidity, Partly cloudy, wind 13.7 km/h
   └── Live API data confirmed (Open-Meteo)

✅ GeocodingTool PASSED
   └── Imphal, Manipur: lat 24.799, lon 93.936, Mountainous, Zone V seismic
   └── Live API data confirmed (OpenStreetMap Nominatim)
```

### Server Startup — Passed ✅
```
Server: HTTP 200 on port 30011
Network: "darc" registered successfully  
Agent: Listed via agent_cli --list
```

### End-to-End LLM Pipeline — NOT TESTED ⚠️
No `.env` file with `GOOGLE_API_KEY` found. The full 7-agent pipeline requires a valid Gemini API key to run.

---

## 5. Issues Found

### 🔴 Critical (Must Fix Before Submission)

1. **No `.env` file** — Can't run the full pipeline without `GOOGLE_API_KEY`
2. **No end-to-end run verified** — Phase 4 exit criteria not met
3. **No demo video** — Hackathon requires "short demo video or live demonstration"

### 🟡 Should Fix (Professionalism / Reviewer Experience)

4. **README clone URL is placeholder**: `https://github.com/your-username/DARC-Project.git`
5. **`tests/test1.py` is empty placeholder** — Looks unfinished to reviewers
6. **Windows Unicode issue**: `₹` symbol in SeverityCalculator output crashes on Windows cp1252 without `PYTHONIOENCODING=utf-8`
7. **`pip` vs `python -m pip`** — `pip` fails with "Access denied" on some Windows setups, not documented

### 🟢 Nice to Have

8. **No API retry/timeout** — Open-Meteo/Nominatim can fail under load
9. **No logging** — Hard to debug agent pipeline failures
10. **`geopy`** mentioned in docs but not in requirements.txt (not actually used)
11. **Gemini rate limiting** — 7 agents on free tier means 2-5 min per run; no fallback

---

## 6. Improvement Recommendations

### Tier 1: Quick Wins (< 30 min each)

| # | Improvement | Impact |
|---|------------|--------|
| A | Fix README clone URL to actual repo | Professionalism |
| B | Delete `tests/test1.py` | Repo hygiene |
| C | Add `PYTHONIOENCODING=utf-8` to batch files | Fixes Windows crash |
| D | Add `python -m pip` note in README troubleshooting | Usability |
| E | Create `.env` file with real API key | Enables full demo |

### Tier 2: Code Robustness (1-2 hours)

| # | Improvement | Impact |
|---|------------|--------|
| F | Add retry logic with exponential backoff to WeatherTool and GeocodingTool | Reliability |
| G | Add structured logging across all tools | Debuggability |
| H | Handle Gemini rate limiting gracefully (backoff between agent calls) | Demo reliability |
| I | Add input validation in HOCON agent parameters | Error handling |

### Tier 3: Feature Enhancements (2-4 hours)

| # | Improvement | Impact |
|---|------------|--------|
| J | Add a `--scenario` CLI flag for pre-defined disaster scenarios | Demo convenience |
| K | Save response output to timestamped JSON file | Audit trail |
| L | Add more comprehensive tests (edge cases, error paths) | Test coverage |
| M | Upgrade model from `gemini-2.5-flash` to ensure consistent prompt following | Output quality |

### Tier 4: Differentiators (4+ hours, if time permits)

| # | Improvement | Impact |
|---|------------|--------|
| N | Simple web dashboard to visualize DARC responses | Judge wow-factor |
| O | Add historical disaster data comparison in Impact Estimator | Credibility |
| P | Multi-language communication support (Hindi/regional) | Real-world readiness |

---

## 7. Overall Assessment

> [!TIP]
> The project architecture is **solid and well-designed**. The 7-agent pipeline with evaluation loop, 3 real CodedTools, and free-tier tech stack is a strong hackathon entry. The main gap is **verification** — the full LLM pipeline hasn't been proven end-to-end, and submission polish items remain.

**Estimated completion**: ~85% done. The remaining ~15% is mostly:
1. Creating `.env` with a Gemini key
2. Running one clean end-to-end scenario
3. Recording a demo video
4. Fixing the quick-win issues (clone URL, test1.py, encoding)

**Ready to proceed with improvements once you confirm.**
