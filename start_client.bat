@echo off
set PYTHONPATH=%CD%
for /f "tokens=2 delims==" %%a in ('findstr GOOGLE_API_KEY .env') do set GOOGLE_API_KEY=%%a
echo Connecting to DARC Agent...
python -m neuro_san.client.agent_cli --agent darc --http --host localhost --port 30011
