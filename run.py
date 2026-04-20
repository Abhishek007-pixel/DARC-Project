import os
import signal
import subprocess
import sys
import threading
import time

from dotenv import load_dotenv

ROOT_DIR = os.path.dirname(os.path.abspath(__file__))
IS_WINDOWS = os.name == "nt"

SERVER_HOST = os.getenv("NEURO_SAN_SERVER_HOST", "localhost")
SERVER_HTTP_PORT = int(os.getenv("NEURO_SAN_SERVER_HTTP_PORT", "30011"))
NSFLOW_HOST = os.getenv("NSFLOW_HOST", "localhost")
NSFLOW_PORT = int(os.getenv("NSFLOW_PORT", "4173"))

server_process = None
nsflow_process = None


def load_env():
    env_path = os.path.join(ROOT_DIR, ".env")
    if os.path.exists(env_path):
        load_dotenv(env_path)
        print(f"Loaded .env from: {env_path}")
    else:
        print("No .env file found — using environment defaults.")


def set_env():
    os.environ["PYTHONPATH"] = ROOT_DIR
    os.environ["AGENT_MANIFEST_FILE"] = os.path.join(
        ROOT_DIR, "registries", "manifest.hocon"
    )
    os.environ["AGENT_TOOL_PATH"] = ROOT_DIR
    os.environ["NEURO_SAN_SERVER_HOST"] = SERVER_HOST
    os.environ["NEURO_SAN_SERVER_HTTP_PORT"] = str(SERVER_HTTP_PORT)
    os.environ["NSFLOW_HOST"] = NSFLOW_HOST
    os.environ["NSFLOW_PORT"] = str(NSFLOW_PORT)
    print(f"AGENT_MANIFEST_FILE = {os.environ['AGENT_MANIFEST_FILE']}")
    print(f"AGENT_TOOL_PATH     = {os.environ['AGENT_TOOL_PATH']}")
    print(f"Server              = {SERVER_HOST}:{SERVER_HTTP_PORT}")
    print(f"NSFlow UI           = {NSFLOW_HOST}:{NSFLOW_PORT}")


def stream_output(pipe, prefix):
    for line in iter(pipe.readline, ""):
        print(f"[{prefix}] {line.rstrip()}")
    pipe.close()


def start_process(command, name):
    kwargs = dict(stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, bufsize=1)
    if not IS_WINDOWS:
        kwargs["start_new_session"] = True
    proc = subprocess.Popen(command, **kwargs)
    threading.Thread(
        target=stream_output, args=(proc.stdout, name), daemon=True
    ).start()
    threading.Thread(
        target=stream_output, args=(proc.stderr, name), daemon=True
    ).start()
    print(f"Started {name} (PID {proc.pid})")
    return proc


def start_server():
    global server_process
    command = [
        sys.executable,
        "-u",
        "-m",
        "neuro_san.service.main_loop.server_main_loop",
        "--http_port",
        str(SERVER_HTTP_PORT),
    ]
    server_process = start_process(command, "NeuroSAN")
    print(f"NeuroSAN server started on port {SERVER_HTTP_PORT}")


def start_nsflow():
    global nsflow_process
    command = [
        sys.executable,
        "-u",
        "-m",
        "uvicorn",
        "nsflow.backend.main:app",
        "--host",
        NSFLOW_HOST,
        "--port",
        str(NSFLOW_PORT),
        "--reload",
    ]
    nsflow_process = start_process(command, "nsflow")
    print(f"nsflow UI started on http://{NSFLOW_HOST}:{NSFLOW_PORT}")


def signal_handler(signum, frame):
    print("\nShutting down...")
    for proc, name in [(server_process, "NeuroSAN"), (nsflow_process, "nsflow")]:
        if proc:
            print(f"Stopping {name} (PID {proc.pid})...")
            if IS_WINDOWS:
                proc.terminate()
            else:
                os.killpg(os.getpgid(proc.pid), signal.SIGTERM)
    sys.exit(0)


def main():
    load_env()
    set_env()

    os.makedirs(os.path.join(ROOT_DIR, "logs"), exist_ok=True)

    signal.signal(signal.SIGINT, signal_handler)
    if not IS_WINDOWS:
        signal.signal(signal.SIGTERM, signal_handler)

    start_server()
    time.sleep(2)
    start_nsflow()

    print("\n" + "=" * 50)
    print("DARC is running. Press Ctrl+C to stop.")
    print("=" * 50 + "\n")

    if nsflow_process:
        nsflow_process.wait()
    if server_process:
        server_process.wait()


if __name__ == "__main__":
    main()
