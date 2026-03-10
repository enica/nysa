from fastapi import APIRouter, Query
from pydantic import BaseModel, Field, field_validator
from typing import Optional
import json

from app.schemas.base import Fail, Success
from app.fortel.destiny.config.config import Config
from app.fortel.model.destiny import Destiny
from app.fortel.model.data import Data
from app.fortel.util.json_util import JsonUtil
from app.models.system.pal_destiny import PalDestiny

router = APIRouter()


class ZiweiRequest(BaseModel):
    # 农历参数
    lunar: Optional[dict] = Field(None, description="农历参数")
    # 阳历参数
    solar: Optional[dict] = Field(None, description="阳历参数")

    @field_validator('lunar', 'solar')
    @classmethod
    def validate_params(cls, v, info):
        if v:
            required_fields = ['year', 'month', 'day', 'bornTimeGround', 'gender']
            for field in required_fields:
                if field not in v:
                    raise ValueError(f"{info.field_name} 参数缺少必要字段: {field}")
            # 设置默认值
            if info.field_name == 'lunar' and 'isLeapMonth' not in v:
                v['isLeapMonth'] = False
            if 'configType' not in v:
                v['configType'] = 'SKY'
        return v


def calculate_ziwei_chart(params):
    """计算紫薇命盘
    
    Args:
        params: 包含出生信息的参数字典
    
    Returns:
        紫薇命盘数据
    """
    # 解析参数
    year = params.get('year')
    month = params.get('month')
    day = params.get('day')
    is_leap_month = params.get('isLeapMonth', False)
    born_time_ground_name = params.get('bornTimeGround')
    config_type_str = params.get('configType', 'SKY')
    gender = params.get('gender')
    
    # 转换配置类型
    config_type = Config.ConfigType.SKY
    if config_type_str == 'SKY':
        config_type = Config.ConfigType.SKY
    elif config_type_str == 'EARTH':
        config_type = Config.ConfigType.EARTH
    elif config_type_str == 'HUMAN':
        config_type = Config.ConfigType.HUMAN
    
    # 转换性别
    sex = Data.Sex.M if gender == 'M' else Data.Sex.F
    
    # 转换时辰
    if born_time_ground_name:
        # 处理时辰名称，移除"時"或"时"后缀
        ground_name = born_time_ground_name.replace('時', '').replace('时', '')
        born_time_ground = Data.GroundTime.getByName(ground_name)
        # 如果没找到，尝试使用"早子"作为默认值
        if not born_time_ground:
            born_time_ground = Data.GroundTime.getByName('早子')
    else:
        born_time_ground = Data.GroundTime.getByName('早子')  # 默认使用早子时
    
    # 创建配置
    config = Config(
        config_type=config_type,
        sex=sex,
        born_year=year,
        born_month=month,
        born_day=day,
        is_double_month=is_leap_month,
        born_time_ground=born_time_ground
    )
    
    # 创建命盘
    destiny = Destiny(config)
    
    # 转换为JSON字符串
    json_str = JsonUtil.to_json(destiny)
    
    # 解析为Python对象返回
    return json.loads(json_str)


@router.post("/calculate", summary="计算紫薇命盘")
async def calculate_ziwei(request: ZiweiRequest):
    """
    计算紫薇命盘
    
    - **lunar**: 农历参数，包含 year, month, day, isLeapMonth, bornTimeGround, configType, gender
    - **solar**: 阳历参数，包含 year, month, day, bornTimeGround, configType, gender
    """
    try:
        # 检查参数有效性
        if not request.lunar and not request.solar:
            return Fail(msg="必须提供农历或阳历参数")
        
        if request.lunar and request.solar:
            return Fail(msg="只能提供农历或阳历参数中的一个")
        
        # 计算紫薇命盘
        params = request.lunar or request.solar
        chart_data = calculate_ziwei_chart(params)
        
        return Success(data=chart_data)
    except Exception as e:
        return Fail(msg=f"计算失败: {str(e)}")


@router.get("/calculate", summary="根据ID计算紫薇命盘")
async def calculate_ziwei_by_id(id: int = Query(..., description="命运记录ID")):
    """
    根据ID从pal_destiny获取记录信息，计算并返回紫薇命盘
    
    - **id**: 命运记录ID
    """
    try:
        # 根据ID从pal_destiny获取记录
        destiny_record = await PalDestiny.get(id=id)
        print(f"获取到的destiny_record: {destiny_record}")
        print(f"destiny_record详情: id={destiny_record.id}, name={destiny_record.name}, year={destiny_record.year}, month={destiny_record.month}, day={destiny_record.day}, isLeapMonth={destiny_record.isLeapMonth}, bornTimeGround={destiny_record.bornTimeGround}, configType={destiny_record.configType}, gender={destiny_record.gender}, lunar={destiny_record.lunar}")
        
        # 构建参数
        params = {
            'year': destiny_record.year,
            'month': destiny_record.month,
            'day': destiny_record.day,
            'isLeapMonth': destiny_record.isLeapMonth == 1,
            'bornTimeGround': destiny_record.bornTimeGround,
            'configType': destiny_record.configType,
            'gender': 'M' if destiny_record.gender == '男' else 'F'
        }
        
        # 计算紫薇命盘
        chart_data = calculate_ziwei_chart(params)
        chart_data['username'] = destiny_record.name
        
        return Success(data=chart_data)
    except Exception as e:
        return Fail(msg=f"计算失败: {str(e)}")
