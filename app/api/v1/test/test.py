from fastapi import APIRouter
from app.schemas.base import Success

router = APIRouter()

@router.get("/ping", summary="测试服务器是否正常运行")
async def ping():
    return Success(msg="Pong", data={"status": "ok"})