from __future__ import annotations

import asyncio
import math
import statistics
import time
from dataclasses import dataclass

import httpx

BASE_URL = "http://localhost:8000"


@dataclass(frozen=True)
class RequestResult:
    elapsed_ms: float
    succeeded: bool


async def send_request(
    client: httpx.AsyncClient,
    semaphore: asyncio.Semaphore,
    path: str,
) -> RequestResult:
    async with semaphore:
        started = time.perf_counter()
        try:
            response = await client.get(path)
            succeeded = response.status_code == 200
        except httpx.HTTPError:
            succeeded = False
        return RequestResult(
            elapsed_ms=(time.perf_counter() - started) * 1_000,
            succeeded=succeeded,
        )


async def exercise(path: str, count: int, concurrency: int) -> list[RequestResult]:
    semaphore = asyncio.Semaphore(concurrency)
    timeout = httpx.Timeout(5.0)
    async with httpx.AsyncClient(base_url=BASE_URL, timeout=timeout) as client:
        return await asyncio.gather(*(send_request(client, semaphore, path) for _ in range(count)))


def percentile(values: list[float], percentile_value: float) -> float:
    ordered = sorted(values)
    index = max(0, math.ceil(percentile_value * len(ordered)) - 1)
    return ordered[index]


def print_summary(path: str, results: list[RequestResult]) -> int:
    latencies = [result.elapsed_ms for result in results]
    failures = sum(not result.succeeded for result in results)
    print(
        f"path={path} count={len(results)} failures={failures} "
        f"median_ms={statistics.median(latencies):.2f} "
        f"p95_ms={percentile(latencies, 0.95):.2f}"
    )
    return failures


async def run() -> int:
    print("Bounded Milestone 0 HTTP health smoke; not the Milestone 14 voice/load gate.")
    live = await exercise("/health/live", count=200, concurrency=20)
    ready = await exercise("/health/ready", count=50, concurrency=10)
    return print_summary("/health/live", live) + print_summary("/health/ready", ready)


if __name__ == "__main__":
    raise SystemExit(asyncio.run(run()))
