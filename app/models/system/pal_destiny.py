from tortoise import fields
from app.models.system.utils import BaseModel, TimestampMixin


class PalDestiny(BaseModel, TimestampMixin):
    """命运模型"""
    id = fields.IntField(pk=True, description="唯一标识符，自动增长")
    name = fields.CharField(max_length=100, description="名字，不能为空")
    year = fields.IntField(description="年，不能为空")
    month = fields.IntField(description="月，不能为空 (1-12)")
    day = fields.IntField(description="日，不能为空 (1-31)")
    hour = fields.IntField(description="时，不能为空 (0-23)")
    isLeapMonth = fields.IntField(default=0, description="是否为闰月: 0 表示非闰月, 1 表示闰月，默认为0")
    bornTimeGround = fields.CharField(max_length=10, null=True, description="出生时的地支 (例如: 子, 丑, 寅...)")
    gender = fields.CharField(max_length=5, description="性别 (例如: '男', '女')，不能为空")
    lunar = fields.CharField(max_length=1, description="农历 为1，阳历为 0")
    solar_year = fields.IntField(null=True, description="阳历 年")
    solar_month = fields.IntField(null=True, description="阳历 月 (1-12)")
    solar_day = fields.IntField(null=True, description="阳历 日 (1-31)")
    year_pillar = fields.CharField(max_length=10, null=True, description="年柱")
    month_pillar = fields.CharField(max_length=10, null=True, description="月柱")
    day_pillar = fields.CharField(max_length=10, null=True, description="日柱")
    hour_pillar = fields.CharField(max_length=10, null=True, description="时柱")
    
    class Meta:
        table = "pal_destiny"
        table_description = "命运表"


__all__ = ["PalDestiny"]
