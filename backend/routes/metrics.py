from fastapi import APIRouter

from services.metrics import metrics

router = APIRouter()


@router.get("/metrics")
def get_metrics():
    return metrics.snapshot()