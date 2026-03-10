from fastapi import APIRouter, Body, Query
from tortoise.expressions import Q
import logging

from app.api.v1.utils import insert_log
from app.controllers.destiny import destiny_controller
from app.models.system import LogType, LogDetailType
from app.schemas.base import Success, SuccessExtra
from app.schemas.destiny import DestinyCreate, DestinyUpdate, DestinySearch

router = APIRouter()
logger = logging.getLogger(__name__)


@router.post("/all", summary="查看命运列表")
async def _(obj_in: DestinySearch):
    try:
        logger.info(f"Received request: {obj_in}")
        
        # 尝试调用destiny_controller.list()方法
        # 构建搜索条件
        search = Q()
        if obj_in.keyword:
            search &= Q(name__icontains=obj_in.keyword)
        if obj_in.name:
            search &= Q(name__icontains=obj_in.name)
        if obj_in.year:
            search &= Q(year=obj_in.year)
        if obj_in.month:
            search &= Q(month=obj_in.month)
        if obj_in.day:
            search &= Q(day=obj_in.day)
        if obj_in.gender:
            search &= Q(gender=obj_in.gender)
        if obj_in.lunar:
            search &= Q(lunar=obj_in.lunar)
        
        # 构建排序
        order = []
        if obj_in.sort_field:
            order.append(f"{obj_in.sort_field}")
        else:
            order.append("-id")
        
        logger.info(f"Search: {search}")
        logger.info(f"Order: {order}")
        
        # 调用控制器获取数据
        total, records = await destiny_controller.list(
            page=obj_in.current,
            page_size=obj_in.size,
            search=search,
            order=order
        )
        
        logger.info(f"Total: {total}")
        logger.info(f"Records: {records}")
        
        # 转换为字典列表
        record_list = []
        for record in records:
            record_list.append(await record.to_dict())
        
        logger.info(f"Record list: {record_list}")
        
        await insert_log(log_type=LogType.AdminLog, log_detail_type=LogDetailType.UserGetList, by_user_id=0)
        return SuccessExtra(data={"records": record_list}, total=total, current=obj_in.current, size=obj_in.size)
    except Exception as e:
        logger.error(f"Error in get destiny list: {str(e)}")
        import traceback
        logger.error(f"Traceback: {traceback.format_exc()}")
        raise


@router.post("/create", summary="创建命运")
async def _(destiny_in: DestinyCreate):
    try:
        logger.info(f"Received request: {destiny_in}")
        new_destiny = await destiny_controller.create(obj_in=destiny_in)
        await insert_log(log_type=LogType.AdminLog, log_detail_type=LogDetailType.UserCreateOne, by_user_id=0)
        return Success(msg="Created Successfully", data={"created_id": new_destiny.id})
    except Exception as e:
        logger.error(f"Error in create destiny: {str(e)}")
        import traceback
        logger.error(f"Traceback: {traceback.format_exc()}")
        raise


@router.delete("/batch", summary="批量删除命运")
async def _(ids: str = Query(...)):
    try:
        logger.info(f"Received request: {ids}")
        deleted_ids = []
        for destiny_id in ids.split(','):
            if destiny_id:
                await destiny_controller.remove(id=int(destiny_id))
                deleted_ids.append(int(destiny_id))
        await insert_log(log_type=LogType.AdminLog, log_detail_type=LogDetailType.UserBatchDeleteOne, by_user_id=0)
        return Success(msg="Deleted Successfully", data={"deleted_ids": deleted_ids})
    except Exception as e:
        logger.error(f"Error in batch delete destiny: {str(e)}")
        import traceback
        logger.error(f"Traceback: {traceback.format_exc()}")
        raise


@router.get("/{destiny_id}", summary="查看命运")
async def get_destiny(destiny_id: int):
    try:
        logger.info(f"Received request: {destiny_id}")
        destiny_obj = await destiny_controller.get(id=destiny_id)
        await insert_log(log_type=LogType.AdminLog, log_detail_type=LogDetailType.UserGetOne, by_user_id=0)
        return Success(data=await destiny_obj.to_dict())
    except Exception as e:
        logger.error(f"Error in get destiny: {str(e)}")
        import traceback
        logger.error(f"Traceback: {traceback.format_exc()}")
        raise


@router.patch("/{destiny_id}", summary="更新命运")
async def _(destiny_id: int, destiny_in: DestinyUpdate):
    try:
        logger.info(f"Received request: {destiny_id}, {destiny_in}")
        await destiny_controller.update(id=destiny_id, obj_in=destiny_in)
        await insert_log(log_type=LogType.AdminLog, log_detail_type=LogDetailType.UserUpdateOne, by_user_id=0)
        return Success(msg="Updated Successfully", data={"updated_id": destiny_id})
    except Exception as e:
        logger.error(f"Error in update destiny: {str(e)}")
        import traceback
        logger.error(f"Traceback: {traceback.format_exc()}")
        raise


@router.delete("/{destiny_id}", summary="删除命运")
async def _(destiny_id: int):
    try:
        logger.info(f"Received request: {destiny_id}")
        await destiny_controller.remove(id=destiny_id)
        await insert_log(log_type=LogType.AdminLog, log_detail_type=LogDetailType.UserDeleteOne, by_user_id=0)
        return Success(msg="Deleted Successfully", data={"deleted_id": destiny_id})
    except Exception as e:
        logger.error(f"Error in delete destiny: {str(e)}")
        import traceback
        logger.error(f"Traceback: {traceback.format_exc()}")
        raise
