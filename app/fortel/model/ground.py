from enum import Enum
from typing import Optional


class Ground(Enum):
    """地支类"""
    
    GROUND_0 = ("子", 0)
    GROUND_1 = ("丑", 1)
    GROUND_2 = ("寅", 2)
    GROUND_3 = ("卯", 3)
    GROUND_4 = ("辰", 4)
    GROUND_5 = ("巳", 5)
    GROUND_6 = ("午", 6)
    GROUND_7 = ("未", 7)
    GROUND_8 = ("申", 8)
    GROUND_9 = ("酉", 9)
    GROUND_10 = ("戌", 10)
    GROUND_11 = ("亥", 11)
    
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
    def getByIndex(cls, index: int) -> 'Ground':
        """根据索引获取Ground"""
        from app.fortel.util.common_util import CommonUtil
        return list(cls)[CommonUtil.mod(index, len(cls))]
    
    @classmethod
    def getByDisplayName(cls, name: str) -> Optional['Ground']:
        """根据显示名称获取Ground"""
        for ground in list(cls):
            if ground.display_name == name:
                return ground
        return None
    
    def shift(self, i: int) -> 'Ground':
        """移位"""
        return self.getByIndex(self.index + i)

# 常量
Ground.COUNT = len(Ground.__members__)
