from enum import Enum
from typing import Optional


class Star(Enum):
    """星曜基类"""
    
    def __init__(self, display_name: str, index: int):
        self.display_name = display_name
        self._index = index
    
    @property
    def displayName(self) -> str:
        return self.display_name
    
    @property
    def index(self) -> int:
        return self._index
    
    def getGround(self, destiny) -> 'Ground':
        """获取星曜所在的地支"""
        raise NotImplementedError("子类必须实现getGround方法")
    
    def __eq__(self, other):
        """相等比较"""
        if isinstance(other, Star):
            return self.__class__ == other.__class__ and self.index == other.index
        return False
    
    def __hash__(self):
        """哈希值"""
        return hash((self.__class__, self.index))
    
    def __str__(self) -> str:
        """字符串表示"""
        return self.display_name
    
    @classmethod
    def getByIndex(cls, index: int) -> 'Star':
        """根据索引获取星曜"""
        from app.fortel.util.common_util import CommonUtil
        return list(cls)[CommonUtil.mod(index, len(cls))]
    
    @classmethod
    def getByDisplayName(cls, name: str) -> Optional['Star']:
        """根据显示名称获取星曜"""
        for star in list(cls):
            if star.display_name == name:
                return star
        return None
