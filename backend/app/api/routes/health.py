from fastapi import APIRouter

router = APIRouter(tags=["health"])


@router.get("/health", summary="Process health")
async def health_check() -> dict[str, str]:
    """Return a lightweight liveness response; dependency readiness is added later."""
    return {"status": "ok", "service": "crypt-api"}
