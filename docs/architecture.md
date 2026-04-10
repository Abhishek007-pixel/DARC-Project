# DARC Architecture

## System Overview

DARC (Disaster Autonomous Response Coordinator) is a 7-agent AI system built on
the Neuro SAN multi-agent orchestration framework. It automates disaster response
coordination, transforming a 6-hour manual process into a 2-minute automated pipeline.

## Agent Network Diagram

```
User Input: "Flood in Guwahati, Assam"
         │
         ▼
┌─────────────────────┐
│  DARC COORDINATOR   │  ← Front Man (Agent 1)
│  (Orchestrator)     │    Routes to all sub-agents
└─────────────────────┘
         │
    ┌────┴────┬──────────┬──────────┬──────────┬──────────┐
    ▼         ▼          ▼          ▼          ▼          ▼
┌───────┐ ┌───────┐  ┌───────┐  ┌───────┐  ┌───────┐  ┌───────┐
│ Alert │ │ Sit.  │  │Impact │  │Resp.  │  │Comms  │  │Eval.  │
│Valida-│ │Analyst│  │Estima-│  │Planner│  │Officer│  │(QA)   │
│  tor  │ │       │  │  tor  │  │       │  │       │  │       │
└───────┘ └───┬───┘  └───┬───┘  └───────┘  └───────┘  └───────┘
  (Agent 2)   │ (Agent3) │ (Agent 4)  (Agent 5)  (Agent 6) (Agent7)
              │          │
         ┌────┴────┐  ┌──┴───────────┐
         │ Weather │  │  Severity    │
         │  Tool   │  │  Calculator  │
         │(Open-   │  │  Tool        │
         │Meteo)   │  │  (Python)    │
         └─────────┘  └──────────────┘
         ┌─────────┐
         │Geocoding│
         │  Tool   │
         │ (OSM)   │
         └─────────┘
```

## Agent Responsibilities

| Agent | Role | Key Output |
|-------|------|------------|
| DARC Coordinator | Orchestration | Final compiled report |
| Alert Validator | Classification | Severity level, activation tier |
| Situation Analyst | Situational awareness | Live weather + geographic context |
| Impact Estimator | Quantification | Affected population, resource needs |
| Response Planner | Action planning | Time-phased action plan |
| Communications Officer | Communication drafting | 3 audience-specific messages |
| Response Evaluator | Quality assurance | Score /60 + deployment recommendation |

## Key Technical Features

- **AAOSA Protocol**: Agents autonomously decide how to delegate tasks
- **Evaluation Loop**: Agent 7 quality-gates the entire response before delivery
- **Live API Integration**: Real weather (Open-Meteo) + geocoding (OpenStreetMap)
- **CodedTools**: Python tools for deterministic calculations alongside LLM reasoning
- **HOCON Configuration**: Entire agent network defined declaratively
