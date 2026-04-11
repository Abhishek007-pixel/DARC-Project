# DARC — Submission Readiness Report

**Generated:** 2026-04-11  
**Reference plan:** `DARC_build_phases_and_architecture.md` (Phases 1–5; Phase 5 = final / demo-ready stage)

---

## Where you stand vs the “final stage” (Phase 5)

| Phase | Goal (short) | Status in this repo |
|-------|----------------|---------------------|
| **1** | Skeleton, deps, env docs | **Done** — layout, `requirements.txt`, `.env.example`, packages |
| **2** | Three CodedTools | **Done** — weather, geocoding, severity calculator |
| **3** | HOCON manifest + 7 agents + tools | **Done** — `registries/manifest.hocon`, `registries/darc.hocon`, `class` paths match Python |
| **4** | Server + client + E2E dry run | **Mostly done** — server starts, `darc` registers, CLI `--list` works; **full LLM pipeline not re-verified here** (no `GOOGLE_API_KEY` in workspace) |
| **5** | Quality, tests, docs hardening | **Partially done** — `tests/test_tools.py`, `docs/architecture.md`, `docs/summary.md`, README exist; some polish and environment caveats remain |

**Bottom line:** You are **not a full phase behind**. Core build is through **Phase 4 operationally** (server + manifest + tools). What is left for submission is mainly **Phase 5 hardening** plus **proving one clean end-to-end run** with a real Gemini key (Phase 4 exit criteria).

**Rough estimate:** about **~15–25%** of “submission polish” remaining — mostly verification, environment notes, and small repo hygiene — assuming the multi-agent run behaves once the API key is set.

---

## What was run (this audit)

Commands and checks executed on the project machine:

1. **`python -m pip install -r requirements.txt`** — succeeded (after initial `pip` “Access is denied”; `python -m pip` worked).
2. **`python -c "import neuro_san"`** — succeeded after install.
3. **`python tests/test_tools.py`** — **failed** on default Windows code page when printing output containing **₹** (`UnicodeEncodeError` cp1252). **Passed** when run with `PYTHONIOENCODING=utf-8`.
4. **`python -m pytest tests/test_tools.py -v`** — **3 passed** (with `PYTHONIOENCODING=utf-8`).
5. **Neuro SAN server** — started with `PYTHONPATH`, `AGENT_MANIFEST_FILE=registries/manifest.hocon`, `AGENT_TOOL_PATH` set; **HTTP 200** on `http://127.0.0.1:30011/`; logs show **network `darc` added**.
6. **`agent_cli --agent darc --http --host localhost --port 30011 --list`** — **listed `darc`** successfully.

---

## Issues to resolve or explicitly handle before submission

### Must fix or mitigate (submission / demo risk)

1. **`GOOGLE_API_KEY` and `.env`**  
   - There was **no `.env`** in the workspace at audit time (expected if not created locally).  
   - **Action:** Every machine used for demo or grading needs a real `.env` (or env vars) with a valid Gemini key. Without it, the **7-agent LLM pipeline cannot complete**.

2. **End-to-end scenario not re-run here**  
   - Phase 4 exit criteria: e.g. “Flood in Guwahati, Assam” through coordinator → all sub-agents → tools → evaluator **/60**.  
   - **Action:** Run **one full scenario** on the submission machine; save logs or a transcript/screenshot for the hackathon packet.

3. **Windows console + Unicode in tests**  
   - `tests/test_tools.py` can **crash on print** when the severity tool returns **₹** in strings (cp1252).  
   - **Actions (pick one):** set `PYTHONIOENCODING=utf-8` in docs/scripts; configure terminal UTF-8; or avoid printing raw dicts / normalize currency symbol in test output.

### Should fix (professionalism / reviewer experience)

4. **`pip` vs `python -m pip` on Windows**  
   - Plain `pip` failed with **“Access is denied”** in this environment; `python -m pip install -r requirements.txt` worked.  
   - **Action:** Document in README troubleshooting: use `python -m pip`.

5. **README clone URL**  
   - Still shows placeholder `https://github.com/your-username/DARC-Project.git`.  
   - **Action:** Replace with the **actual** repository URL before submission.

6. **Stale / empty test file**  
   - `tests/test1.py` is only a placeholder comment.  
   - **Action:** Delete it or turn it into a real test (avoid looking unfinished).

### Nice to have (Phase 5 optional items)

7. **`geopy`**  
   - Original phased plan mentioned `geopy`; current `requirements.txt` does not include it (tools use `requests` + APIs).  
   - **Action:** Only add if you use it; otherwise align the old doc or add a one-line note “geopy optional / not used.”

8. **Manifest format vs older doc**  
   - `DARC_build_phases_and_architecture.md` shows a `manifest` → `darc` → path style; the repo uses Neuro SAN 0.6 style **`{ "darc.hocon": true }`**, which correctly exposes the **`darc`** network (extension stripped).  
   - **Action:** No code change required; optional doc tweak to avoid confusing new readers.

9. **Retries / timeouts for external APIs** (Phase 5 optional)  
   - Open-Meteo and Nominatim can fail or rate-limit under load.  
   - **Action:** Optional robustness for demo day.

10. **Gemini rate limits**  
    - README already notes RPM limits; a **7-agent** run is slow on free tier.  
    - **Action:** Plan demo timing or use a key with adequate quota; keep a **cached transcript** if live run is risky.

---

## Quick pre-submission checklist

- [ ] Create `.env` from `.env.example` with a **working** `GOOGLE_API_KEY`.  
- [ ] `python -m pip install -r requirements.txt`  
- [ ] Set `PYTHONPATH` to project root; `AGENT_MANIFEST_FILE=registries/manifest.hocon`; `AGENT_TOOL_PATH` to project root (see `start_server.bat`).  
- [ ] Run `python tests/test_tools.py` or pytest with **UTF-8** output on Windows.  
- [ ] Start server → start client → run **one full** disaster scenario; confirm final report + **evaluator score**.  
- [ ] Update README **clone URL** and any **troubleshooting** (pip, encoding, missing key).  
- [ ] Remove or implement `tests/test1.py`.  
- [ ] Optional: record a **short demo video** or attach **sample output** for judges.

---

## Files referenced

| Artifact | Role |
|----------|------|
| `start_server.bat` / `start_client.bat` | Windows one-click run; reads `GOOGLE_API_KEY` from `.env` via `findstr` |
| `registries/manifest.hocon` | Enables `darc.hocon` network as `darc` |
| `registries/darc.hocon` | 7 agents + 3 coded tools |
| `tests/test_tools.py` | Offline/network tests for tools |
| `docs/architecture.md`, `docs/summary.md` | Phase 5 documentation |

---

*This file is a snapshot of readiness at generation time. Re-run the checklist after any change to HOCON, tools, or dependencies.*
