from fastapi import APIRouter

from .auth import router_auth
from .route import router_route
from .system_manage import router_system_manage
from .ziwei import router_ziwei
from .destiny import router as router_destiny
from .test import router as router_test

v1_router = APIRouter()

v1_router.include_router(router_auth, prefix="/auth", tags=["权限认证"])
v1_router.include_router(router_route, prefix="/route", tags=["路由管理"])
v1_router.include_router(router_system_manage, prefix="/system-manage", tags=["系统管理"])
v1_router.include_router(router_ziwei, prefix="/ziwei", tags=["紫薇命盘"])
v1_router.include_router(router_destiny, prefix="/destiny", tags=["命运管理"])
v1_router.include_router(router_test, prefix="/test", tags=["测试"])
