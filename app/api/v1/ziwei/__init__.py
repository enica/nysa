from fastapi import APIRouter
from .ziwei import router

router_ziwei = APIRouter()
router_ziwei.include_router(router, tags=["紫薇命盘"])
