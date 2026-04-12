@echo off
set PYTHONPATH=%CD%
set PYTHONIOENCODING=utf-8
for /f "tokens=2 delims==" %%a in ('findstr MISTRAL_API_KEY .env') do set MISTRAL_API_KEY=%%a
echo Connecting to DARC Agent...
python -m neuro_san.client.agent_cli --agent darc --http --host localhost --port 30011
