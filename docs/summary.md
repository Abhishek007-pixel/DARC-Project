# DARC — Project Summary

## Problem Statement

When a disaster strikes in India, the first 6 hours are critical. During this window,
disaster management officials must simultaneously: classify the severity, gather
situational data, estimate impact, write a response plan, and draft communications
for multiple audiences — all manually, while the disaster is unfolding.

India averages 1,000+ disaster-related deaths per year from floods alone.
The bottleneck is the initial response lag.

## Solution

DARC automates the entire initial response pipeline using 7 specialized AI agents
that collaborate in under 2 minutes. It is not a chatbot — it is a system that acts:
fetching real data, making estimates, and producing ready-to-send communications.

## What Makes DARC Different

1. **7-agent specialization**: Each agent has a single, specific job
2. **Evaluation loop**: Agent 7 scores the response before delivery (QA gate)
3. **Live APIs**: Real weather and geocoding data — not simulated
4. **3 communication audiences**: Public / NGO / Government drafts in one run
5. **Full Neuro SAN feature utilization**: Front man + sub-agents, CodedTools,
   AAOSA protocol, evaluation loops, external API integration

## Technology Stack

| Component | Technology | Cost |
|-----------|-----------|------|
| Agent framework | Neuro SAN | Free (Apache-2.0) |
| LLM | Google Gemini 2.0 Flash | Free (1,500 req/day) |
| Weather data | Open-Meteo API | Free (no key) |
| Geocoding | OpenStreetMap Nominatim | Free (no key) |
| Language | Python 3.11+ | Free |

## Impact

DARC can reduce initial disaster response coordination time from 6 hours to under
2 minutes, directly accelerating the activation of NDRF teams, relief camps,
and inter-agency coordination — saving lives in the critical first-response window.
