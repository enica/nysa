from enum import Enum
from typing import Optional


class Sky(Enum):
    """天干类"""
    
    SKY_0 = ("甲", 0)
    SKY_1 = ("乙", 1)
    SKY_2 = ("丙", 2)
    SKY_3 = ("丁", 3)
    SKY_4 = ("戊", 4)
    SKY_5 = ("己", 5)
    SKY_6 = ("庚", 6)
    SKY_7 = ("辛", 7)
    SKY_8 = ("壬", 8)
    SKY_9 = ("癸", 9)
    
    def __init__(self, display_name: str, index: int):
        self.display_name = display_name
        self.index = index
    
    @property
    def displayName(self) -> str:
        return self.display_name
    
    @property
    def index(self) -> int:
        return self._index
    
    @index.setter
    def index(self, value: int):
        self._index = value
    
    @classmethod
    def getByIndex(cls, index: int) -> 'Sky':
        """根据索引获取Sky"""
        from app.fortel.util.common_util import CommonUtil
        return list(cls)[CommonUtil.mod(index, len(cls))]
    
    @classmethod
    def getByDisplayName(cls, name: str) -> Optional['Sky']:
        """根据显示名称获取Sky"""
        for sky in list(cls):
            if sky.display_name == name:
                return sky
        return None
    
    def shift(self, i: int) -> 'Sky':
        """移位"""
        return self.getByIndex(self.index + i)

# 常量
Sky.COUNT = len(Sky.__members__)
