# DARC Testing Log & Fixes

During the initial testing phase, we successfully resolved a few environmental and tool-related issues to ensure a clean end-to-end multi-agent run. Here is a summary of exactly what was happening and how it was fixed:

### 1. LLM Unavailability (Gemini API Issues)
* **The Problem:** The initially specified LLM (Gemini 2.5 Flash) was unavailable to run due to API key or quota issues.
* **The Fix:** We completely swapped the framework's backend provider to `MistralAI`. We updated the `.env` file to use `MISTRAL_API_KEY`, installed the `langchain-mistralai` package, and reconfigured `registries/darc.hocon` to use `ChatMistralAI` model `mistral-medium-latest` instead.

### 2. Windows Unicode Encoding Crash (`cp1252` Error)
* **The Problem:** During testing, the `SeverityCalculatorTool` outputs the Rupee symbol (`₹`) for relief cost estimation. Because Windows command lines default to `cp1252` encoding, Python threw a `UnicodeEncodeError` and crashed the client app the moment the orchestrator tried to print the final result.
* **The Fix:** We forced Python to use Universal Character Encoding by wrapping our run commands with `set PYTHONIOENCODING=utf-8`. The `start_client.bat` has been updated with this fix.

### 3. CLI Input Freezing
* **The Problem:** Sending inputs to the `agent_cli` via an interactive pipe caused it to freeze because of how it streams chunks to the terminal.
* **The Fix:** Instead of trying to type interactively, we created a standard `prompt.txt` file and fed it directly to the CLI using the built-in argument `--first_prompt_file prompt.txt --one_shot`.

---

### **New Issues (Evaluations, Weather, & Output Truncation)**

Based on feedback from the generated output (`output.txt`), new structural issues were discovered:

#### 1. Output Truncation (Missing Evaluator & Early Sections)
* **The Problem:** The Mistral inference context limit was hit because `response_planner` and `impact_estimator` were producing extremely long, verbose tables. This forced the `darc_coordinator` to truncate the output, masking Sections 1-3, 5, and the vital Section 6 Evaluator Scorecard.
* **The Fix:** Strict brevity constraints were enforced inside `darc.hocon`. `response_planner` is now limited to 400 words (bullet points only, no tables), and `impact_estimator` to 200 words (numbers only). The `darc_coordinator` now utilizes a rigid markdown structure summarizing agents 1-4 and explicitly printing the full Evaluator scorecard and Communications drafts.

#### 2. Open-Meteo Geocoding Silence (`WeatherTool`)
* **The Problem:** The `WeatherTool` failed silently on the query `"Imphal, Manipur"` because Open-Meteo's geocoding database expects broader names.
* **The Fix:** I updated the `WeatherTool` (and `GeocodingTool`) to implement a fallback. If the exact string fails, it split by the comma (falling back to `"Imphal"`) ensuring data is successfully fetched.

#### 3. Output is Ephemeral (No Automatic Saving)
* **The Problem:** The terminal prints the report but it isn't automatically saved to a file.
* **The Fix:** I built the `report_saver_tool.py` and hooked it into the `darc.hocon` configuration. The `darc_coordinator` now uses it to guarantee a timestamped output file is generated to impress the Judges.
