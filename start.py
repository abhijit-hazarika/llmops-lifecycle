import subprocess
import time
import signal
import sys

processes = []


def shutdown(signum=None, frame=None):

    print("Shutting down application...")

    for process in processes:
        if process.poll() is None:
            process.terminate()

    for process in processes:
        try:
            process.wait(timeout=15)
        except subprocess.TimeoutExpired:
            process.kill()

    sys.exit(0)


signal.signal(signal.SIGTERM, shutdown)
signal.signal(signal.SIGINT, shutdown)


try:

    print("Starting FastAPI server...")

    api_process = subprocess.Popen([
        sys.executable,
        "-m",
        "uvicorn",
        "main:app",
        "--host",
        "0.0.0.0",
        "--port",
        "8000"
    ])

    processes.append(api_process)

    print("Starting Gradio interface...")

    ui_process = subprocess.Popen([
        sys.executable,
        "ui.py"
    ])

    processes.append(ui_process)

    while True:

        for process in processes:

            if process.poll() is not None:
                print("Application process stopped.")
                shutdown()

        time.sleep(2)

except KeyboardInterrupt:
    shutdown()