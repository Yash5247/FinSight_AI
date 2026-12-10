"""Read benchmark output. Missing results are reported as not executed."""

import json
from pathlib import Path

from fastapi import APIRouter

from app.config import get_settings

router = APIRouter(prefix="/benchmarks", tags=["Benchmarks"])


@router.get("/latest")
async def latest() -> dict:
    settings = get_settings()
    path = Path(settings.benchmark_results_path)
    if not path.is_absolute():
        path = Path(__file__).resolve().parents[2] / path
    if not path.exists():
        return {
            "executed": False,
            "live_api": "not_executed",
            "detail": "No benchmark result file is present. Run python -m benchmarks.run_benchmark from the backend directory.",
        }
    with path.open(encoding="utf-8") as handle:
        payload = json.load(handle)
    payload["executed"] = True
    return payload
