from enum import Enum
from typing import Optional


class Temple(Enum):
    """宫垣类"""
    
    TEMPLE_BODY = ("身宫", 0)
    TEMPLE_DESTINY = ("命宫", 1)
    TEMPLE_BROTHER = ("兄弟", 2)
    TEMPLE_SPOUSE = ("夫妻", 3)
    TEMPLE_CHILD = ("子女", 4)
    TEMPLE_FORTUNE = ("财帛", 5)
    TEMPLE_HEALTH = ("疾厄", 6)
    TEMPLE_TRAVEL = ("迁移", 7)
    TEMPLE_FRIEND = ("交友", 8)
    TEMPLE_CAREER = ("事业", 9)
    TEMPLE_PROPERTY = ("田宅", 10)
    TEMPLE_PARENT = ("父母", 11)
    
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
    def getByIndex(cls, index: int) -> 'Temple':
        """根据索引获取Temple"""
        from app.fortel.util.common_util import CommonUtil
        return list(cls)[CommonUtil.mod(index, len(cls))]
    
    @classmethod
    def getByDisplayName(cls, name: str) -> Optional['Temple']:
        """根据显示名称获取Temple"""
        for temple in list(cls):
            if temple.display_name == name:
                return temple
        return None
    

# 常量
Temple.COUNT = len(Temple.__members__)
