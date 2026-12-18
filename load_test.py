import requests
import time
import os
import statistics
from concurrent.futures import ThreadPoolExecutor, as_completed

API_URL = os.getenv(
    "API_URL",
    "http://127.0.0.1:8000/generate"
)

PROMPT = "Suggest three practical ways to manage everyday stress."


def send_request(request_id):

    start_time = time.perf_counter()

    try:

        response = requests.post(
            API_URL,
            json={
                "prompt": PROMPT,
                "max_new_tokens": 100,
                "temperature": 0.7
            },
            timeout=300
        )

        response.raise_for_status()

        result = response.json()

        latency = time.perf_counter() - start_time

        print(
            f"Request {request_id}: SUCCESS | "
            f"Latency: {latency:.2f}s | "
            f"Tokens: {result['total_tokens']}"
        )

        return {
            "success": True,
            "latency": latency,
            "tokens": result["total_tokens"],
            "inference_latency": result["latency_seconds"]
        }

    except Exception as error:

        latency = time.perf_counter() - start_time

        print(f"Request {request_id}: FAILED | {error}")

        return {
            "success": False,
            "latency": latency,
            "tokens": 0,
            "inference_latency": 0
        }


def run_load_test(concurrent_users, total_requests):

    print("\n" + "=" * 60)
    print(f"Concurrent Users: {concurrent_users}")
    print(f"Total Requests: {total_requests}")
    print("=" * 60)

    start_time = time.perf_counter()

    results = []

    with ThreadPoolExecutor(
        max_workers=concurrent_users
    ) as executor:

        futures = [
            executor.submit(send_request, request_id)
            for request_id in range(1, total_requests + 1)
        ]

        for future in as_completed(futures):
            results.append(future.result())

    duration = time.perf_counter() - start_time

    successful = [
        result for result in results
        if result["success"]
    ]

    success_count = len(successful)
    failure_count = total_requests - success_count

    latencies = [
        result["latency"] for result in successful
    ]

    total_tokens = sum(
        result["tokens"] for result in successful
    )

    print("\nLOAD TEST SUMMARY")
    print("-" * 60)

    print(f"Concurrent Users       : {concurrent_users}")
    print(f"Total Requests         : {total_requests}")
    print(f"Successful Requests    : {success_count}")
    print(f"Failed Requests        : {failure_count}")

    print(
        f"Success Rate           : "
        f"{success_count / total_requests * 100:.2f}%"
    )

    if latencies:

        print(
            f"Average Latency        : "
            f"{statistics.mean(latencies):.2f} seconds"
        )

        print(
            f"Minimum Latency        : "
            f"{min(latencies):.2f} seconds"
        )

        print(
            f"Maximum Latency        : "
            f"{max(latencies):.2f} seconds"
        )

        print(
            f"Average Inference Time : "
            f"{statistics.mean(r['inference_latency'] for r in successful):.2f} seconds"
        )

    print(f"Total Tokens           : {total_tokens}")
    print(f"Total Test Duration    : {duration:.2f} seconds")

    print(
        f"Throughput             : "
        f"{success_count / duration:.3f} requests/sec"
    )

    print("=" * 60)


if __name__ == "__main__":

    run_load_test(1, 5)

    run_load_test(3, 9)

    run_load_test(5, 15)