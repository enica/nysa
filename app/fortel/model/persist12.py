from enum import Enum


class Persist12(Enum):
    """十二长生类"""
    
    CHANG_Sheng = ("长生", 0)
    MU_Yu = ("沐浴", 1)
    GUAN_Dai = ("冠带", 2)
    LIN_Guan = ("临官", 3)
    DI_Wang = ("帝旺", 4)
    SHUAI = ("衰", 5)
    BING = ("病", 6)
    SI = ("死", 7)
    MU = ("墓", 8)
    JUE = ("绝", 9)
    TAi = ("胎", 10)
    YANG = ("养", 11)
    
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
