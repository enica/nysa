from fastapi import APIRouter

from app.api.v1.destiny.destiny import router as destiny_router

router = APIRouter()

router.include_router(destiny_router, tags=["destiny"])
