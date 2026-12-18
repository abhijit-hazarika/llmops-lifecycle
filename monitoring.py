import os
import wandb
from threading import Lock
from dotenv import load_dotenv

load_dotenv()

monitoring_lock = Lock()

request_count = 0
success_count = 0
failure_count = 0

run = wandb.init(
    project=os.getenv("WANDB_PROJECT", "llmops-lifecycle"),
    entity=os.getenv("WANDB_ENTITY"),
    name="local-docker-llmops",
    config={
        "model": os.getenv("MODEL_NAME"),
        "deployment": "Docker Desktop",
        "device": "CPU",
        "framework": "FastAPI"
    }
)


def log_metrics(result, request_latency):

    global request_count, success_count

    with monitoring_lock:

        request_count += 1
        success_count += 1

        run.log({
            "request_count": request_count,
            "success_count": success_count,
            "failure_count": failure_count,
            "success_rate": success_count / request_count * 100,
            "input_tokens": result["input_tokens"],
            "output_tokens": result["output_tokens"],
            "total_tokens": result["total_tokens"],
            "inference_latency_seconds": result["latency_seconds"],
            "request_latency_seconds": request_latency,
            "request_success": 1
        })


def log_failure(request_latency):

    global request_count, failure_count

    with monitoring_lock:

        request_count += 1
        failure_count += 1

        run.log({
            "request_count": request_count,
            "success_count": success_count,
            "failure_count": failure_count,
            "success_rate": success_count / request_count * 100,
            "request_latency_seconds": request_latency,
            "request_success": 0
        })


def log_feedback(rating):

    with monitoring_lock:

        run.log({
            "user_feedback": rating
        })


def close_monitoring():

    run.finish()