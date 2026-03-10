from enum import Enum, auto
from typing import Dict, List, Optional, Tuple


class Data:
    """数据常量和枚举类"""
    
    NUM_CELLS = 12
    
    class Calendar(Enum):
        """日历类型"""
        LUNAR = auto()
        SOLAR = auto()
    
    class GroundTime(Enum):
        """地支时辰"""
        GROUND_0 = ("早子", 0, "00:00am-00:59am", 0, 1)
        GROUND_1 = ("丑", 1, "01:00am-02:59am", 1, 3)
        GROUND_2 = ("寅", 2, "03:00am-04:59am", 3, 5)
        GROUND_3 = ("卯", 3, "05:00am-06:59am", 5, 7)
        GROUND_4 = ("辰", 4, "07:00am-08:59am", 7, 9)
        GROUND_5 = ("巳", 5, "09:00am-10:59am", 9, 11)
        GROUND_6 = ("午", 6, "11:00am-12:59pm", 11, 13)
        GROUND_7 = ("未", 7, "13:00pm-14:59pm", 13, 15)
        GROUND_8 = ("申", 8, "15:00pm-16:59pm", 15, 17)
        GROUND_9 = ("酉", 9, "17:00pm-18:59pm", 17, 19)
        GROUND_10 = ("戌", 10, "19:00pm-20:59pm", 19, 21)
        GROUND_11 = ("亥", 11, "21:00pm-22:59pm", 21, 23)
        GROUND_12 = ("夜子", 12, "23:00pm-23:59pm", 23, 24)
        
        def __init__(self, display_name: str, index: int, time_period: str, start_hour: int, end_hour: int):
            self.display_name = display_name
            self.index = index
            self.time_period = time_period
            self.start_hour = start_hour
            self.end_hour = end_hour
        
        @property
        def displayName(self) -> str:
            return self.display_name
        
        @property
        def index(self) -> int:
            return self._index
        
        @index.setter
        def index(self, value: int):
            self._index = value
        
        @property
        def timePeriod(self) -> str:
            return self.time_period
        
        @property
        def startHour(self) -> int:
            return self.start_hour
        
        @property
        def endHour(self) -> int:
            return self.end_hour
        
        def getGround(self):
            """获取对应的地支"""
            from app.fortel.model.ground import Ground
            return Ground.getByIndex(self.index % 12)
        
        @classmethod
        def getByIndex(cls, index: int) -> 'GroundTime':
            """根据索引获取GroundTime"""
            from app.fortel.util.common_util import CommonUtil
            return list(cls.__members__.values())[CommonUtil.mod(index, len(cls.__members__))]
        
        @classmethod
        def getByName(cls, name: str) -> Optional['GroundTime']:
            """根据名称获取GroundTime"""
            if name:
                for ground_time in cls.__members__.values():
                    if ground_time.display_name == name:
                        return ground_time
            return None
        
        def shift(self, i: int) -> 'GroundTime':
            """移位"""
            return self.getByIndex(self.index + i)
    
    class ChineseMonth(Enum):
        """农历月份"""
        MONTH1 = "一月"
        MONTH2 = "二月"
        MONTH3 = "三月"
        MONTH4 = "四月"
        MONTH5 = "五月"
        MONTH6 = "六月"
        MONTH7 = "七月"
        MONTH8 = "八月"
        MONTH9 = "九月"
        MONTH10 = "十月"
        MONTH11 = "十一月"
        MONTH12 = "十二月"
        
        def __init__(self, display_name: str):
            self.display_name = display_name
        
        @property
        def displayName(self) -> str:
            return self.display_name
    
    class ChineseDay(Enum):
        """农历日期"""
        DAY1 = "初一"
        DAY2 = "初二"
        DAY3 = "初三"
        DAY4 = "初四"
        DAY5 = "初五"
        DAY6 = "初六"
        DAY7 = "初七"
        DAY8 = "初八"
        DAY9 = "初九"
        DAY10 = "初十"
        DAY11 = "十一"
        DAY12 = "十二"
        DAY13 = "十三"
        DAY14 = "十四"
        DAY15 = "十五"
        DAY16 = "十六"
        DAY17 = "十七"
        DAY18 = "十八"
        DAY19 = "十九"
        DAY20 = "二十"
        DAY21 = "廿一"
        DAY22 = "廿二"
        DAY23 = "廿三"
        DAY24 = "廿四"
        DAY25 = "廿五"
        DAY26 = "廿六"
        DAY27 = "廿七"
        DAY28 = "廿八"
        DAY29 = "廿九"
        DAY30 = "三十"
        
        def __init__(self, display_name: str):
            self.display_name = display_name
        
        @property
        def displayName(self) -> str:
            return self.display_name
    
    class DoubleMonth:
        """闰月处理"""
        
        year_double_month_mapping: Dict[int, int] = None
        
        @classmethod
        def _get_year_double_month_mapping(cls) -> Dict[int, int]:
            """获取年闰月映射"""
            mapping = {}
            year_double_month_matrix = [
                [],  # 1
                [1890, 1909, 1917, 1928, 1947, 2004, 2023, 2042],  # 2
                [1860, 1879, 1898, 1936, 1955, 1966, 1993, 2031, 2050],  # 3
                [1849, 1868, 1887, 1906, 1925, 1944, 1963, 1974, 1982, 2001, 2012, 2020],  # 4
                [1857, 1865, 1876, 1884, 1895, 1903, 1914, 1922, 1933, 1952, 1971, 1990, 1998, 2009, 2028, 2039, 2047],  # 5
                [1873, 1892, 1911, 1930, 1941, 1960, 1979, 1987, 2017, 2025, 2036],  # 6
                [1854, 1881, 1919, 1938, 1949, 1968, 2006, 2044],  # 7
                [1851, 1862, 1900, 1957, 1976, 1995],  # 8
                [2014],  # 9
                [1870, 1984],  # 10
                [2033],  # 11
                []  # 12
            ]
            
            for i in range(len(year_double_month_matrix)):
                for year in year_double_month_matrix[i]:
                    mapping[year] = i + 1
            
            return mapping
        
        @classmethod
        def getYearDoubleMonth(cls, year: int) -> Optional[int]:
            """获取年份对应的闰月"""
            if cls.year_double_month_mapping is None:
                cls.year_double_month_mapping = cls._get_year_double_month_mapping()
            return cls.year_double_month_mapping.get(year)
        
        @classmethod
        def checkDoubleMonthValid(cls, year: int, month: int) -> bool:
            """检查闰月是否有效"""
            double_month = cls.getYearDoubleMonth(year)
            return double_month == month if double_month is not None else False
    
    class Sex(Enum):
        """性别"""
        M = "男"
        F = "女"
        
        def __init__(self, display_name: str):
            self.display_name = display_name
        
        @property
        def displayName(self) -> str:
            return self.display_name
        
        def __str__(self) -> str:
            return self.display_name
        
        @classmethod
        def getByName(cls, name: str) -> Optional['Sex']:
            """根据名称获取Sex"""
            if name:
                for sex in cls.__members__.values():
                    if sex.name == name.upper():
                        return sex
            return None
    
    class ShadowLight(Enum):
        """阴阳"""
        SHADOW = "陰"
        LIGHT = "陽"
        
        def __init__(self, display_name: str):
            self.display_name = display_name
        
        @property
        def displayName(self) -> str:
            return self.display_name
        
        def __str__(self) -> str:
            return self.display_name
    
    class FiveElement(Enum):
        """五行"""
        GOLD = ("金四局", 4)
        WOOD = ("木三局", 3)
        EARTH = ("土五局", 5)
        WATER = ("水二局", 2)
        FIRE = ("火六局", 6)
        
        def __init__(self, display_name: str, number: int):
            self.display_name = display_name
            self.number = number
        
        @property
        def displayName(self) -> str:
            return self.display_name
        
        @displayName.setter
        def displayName(self, value: str):
            self.display_name = value
        
        @property
        def number(self) -> int:
            return self._number
        
        @number.setter
        def number(self, value: int):
            self._number = value
    
    class Direction(Enum):
        """方向"""
        CLOCKWISE = 1
        ANTICLOCKWISE = -1
        
        def __init__(self, number: int):
            self.number = number
        
        @property
        def number(self) -> int:
            return self._number
        
        @number.setter
        def number(self, value: int):
            self._number = value
    
    class Luck(Enum):
        """运势"""
        LUCK = auto()
        NEUTRAL = auto()
        BAD_LUCK = auto()
    
    class StarEnergyLevel(Enum):
        """星曜能量等级"""
        TEMPLE = (7, "庙", "⊕")
        GOOD = (6, "旺", "Ｏ")
        GAIN = (5, "得", "△")
        BENEFIT = (4, "利", "□")
        NORMAL = (3, "平", "　")
        NO = (2, "不", "×")
        GROUND = (1, "陷", "▲")
        
        def __init__(self, level: int, display_name: str, display_symbol: str):
            self.level = level
            self.display_name = display_name
            self.display_symbol = display_symbol
        
        @property
        def level(self) -> int:
            return self._level
        
        @level.setter
        def level(self, value: int):
            self._level = value
        
        @property
        def displayName(self) -> str:
            return self.display_name
        
        @property
        def displaySymbol(self) -> str:
            return self.display_symbol
        
        @classmethod
        def getByLevel(cls, level: int) -> 'StarEnergyLevel':
            """根据等级获取StarEnergyLevel"""
            if level == 7:
                return cls.TEMPLE
            elif level == 6:
                return cls.GOOD
            elif level == 5:
                return cls.GAIN
            elif level == 4:
                return cls.BENEFIT
            elif level == 3:
                return cls.NORMAL
            elif level == 2:
                return cls.NO
            elif level == 1:
                return cls.GROUND
            else:
                return cls.NORMAL
    
    # 六煞
    BAD_STARS = []
    
    # 六煞加上化忌
    BAD_STARS_AND_REACTION_PROBLEM = []
    
    # 四煞
    FOUR_BAD_STARS = []
    
    # 四煞加上化忌
    FOUR_BAD_STARS_AND_REACTION_PROBLEM = []
    
    # 空曜
    EMPTY_STARS = []
    
    # 吉曜
    GOOD_STARS = []
    
    # 吉曜加上化禄
    GOOD_STARS_AND_REACTION_TREASURE = []
    
    # 桃花星
    ROMANCE_STARS = []
    
    # 运行时小星
    RUNTIME_MINOR_STARS = []
    
    # 五行映射表
    fiveElementMap = [
        [FiveElement.GOLD, FiveElement.WATER, FiveElement.FIRE, FiveElement.GOLD, FiveElement.WATER, FiveElement.FIRE],
        [FiveElement.WATER, FiveElement.FIRE, FiveElement.EARTH, FiveElement.WATER, FiveElement.FIRE, FiveElement.EARTH],
        [FiveElement.FIRE, FiveElement.EARTH, FiveElement.WOOD, FiveElement.FIRE, FiveElement.EARTH, FiveElement.WOOD],
        [FiveElement.EARTH, FiveElement.WOOD, FiveElement.GOLD, FiveElement.EARTH, FiveElement.WOOD, FiveElement.GOLD],
        [FiveElement.WOOD, FiveElement.GOLD, FiveElement.WATER, FiveElement.WOOD, FiveElement.GOLD, FiveElement.WATER]
    ]


# 初始化常量
# 注意：由于循环依赖，这些常量需要在所有类定义完成后初始化
def init_data_constants():
    """初始化数据常量"""
    from app.fortel.model.minor_star import MinorStar
    from app.fortel.model.mini_star import MiniStar
    from app.fortel.model.star_reaction import StarReaction
    
    # 六煞
    Data.BAD_STARS = [
        MinorStar.MINOR_STAR_EMPTY_GROUND,
        MinorStar.MINOR_STAR_GROUND_DISASTER,
        MinorStar.MINOR_STAR_FIRE_BURN,
        MinorStar.MINOR_STAR_INVISIBLE_PROBLEM,
        MinorStar.MINOR_STAR_FAILURE,
        MinorStar.MINOR_STAR_HINDER
    ]
    
    # 六煞加上化忌
    Data.BAD_STARS_AND_REACTION_PROBLEM = [
        MinorStar.MINOR_STAR_EMPTY_GROUND,
        MinorStar.MINOR_STAR_GROUND_DISASTER,
        MinorStar.MINOR_STAR_FIRE_BURN,
        MinorStar.MINOR_STAR_INVISIBLE_PROBLEM,
        MinorStar.MINOR_STAR_FAILURE,
        MinorStar.MINOR_STAR_HINDER,
        StarReaction.STAR_TO_PROBLEM
    ]
    
    # 四煞
    Data.FOUR_BAD_STARS = [
        MinorStar.MINOR_STAR_FIRE_BURN,
        MinorStar.MINOR_STAR_INVISIBLE_PROBLEM,
        MinorStar.MINOR_STAR_FAILURE,
        MinorStar.MINOR_STAR_HINDER
    ]
    
    # 四煞加上化忌
    Data.FOUR_BAD_STARS_AND_REACTION_PROBLEM = [
        MinorStar.MINOR_STAR_FIRE_BURN,
        MinorStar.MINOR_STAR_INVISIBLE_PROBLEM,
        MinorStar.MINOR_STAR_FAILURE,
        MinorStar.MINOR_STAR_HINDER,
        StarReaction.STAR_TO_PROBLEM
    ]
    
    # 空曜
    Data.EMPTY_STARS = [
        MinorStar.MINOR_STAR_EMPTY_GROUND,
        MiniStar.MINI_STAR_EMPTY_SKY,
        MiniStar.MINI_STAR_LAZY_SKY,
        MiniStar.MINI_STAR_LAZY_SKY2,
        MiniStar.MINI_STAR_INTERRUPT_SKY,
        MiniStar.MINI_STAR_INTERRUPT_SKY2
    ]
    
    # 吉曜
    Data.GOOD_STARS = [
        MinorStar.MINOR_STAR_CLOTH,
        MinorStar.MINOR_STAR_CLEVER,
        MinorStar.MINOR_STAR_SKILL,
        MinorStar.MINOR_STAR_HONOR,
        MinorStar.MINOR_STAR_HONOR2,
        MinorStar.MINOR_STAR_LEFT_SUPPORT,
        MinorStar.MINOR_STAR_RIGHT_SUPPORT
    ]
    
    # 吉曜加上化禄
    Data.GOOD_STARS_AND_REACTION_TREASURE = [
        MinorStar.MINOR_STAR_CLOTH,
        MinorStar.MINOR_STAR_CLEVER,
        MinorStar.MINOR_STAR_SKILL,
        MinorStar.MINOR_STAR_HONOR,
        MinorStar.MINOR_STAR_HONOR2,
        MinorStar.MINOR_STAR_LEFT_SUPPORT,
        MinorStar.MINOR_STAR_RIGHT_SUPPORT,
        StarReaction.STAR_TO_TREASURE
    ]
    
    # 桃花星
    Data.ROMANCE_STARS = [
        MinorStar.MINOR_STAR_SKILL,
        MiniStar.MINI_STAR_SKY_ROMANTIC,
        MiniStar.MINI_STAR_BAD_ROMANCE,
        MiniStar.MINI_STAR_BAD_ROMANCE2,
        MiniStar.MINI_STAR_RED_MARRIAGE
    ]
    
    # 运行时小星
    Data.RUNTIME_MINOR_STARS = [
        MinorStar.MINOR_STAR_CLEVER,
        MinorStar.MINOR_STAR_CLOTH,
        MinorStar.MINOR_STAR_EMPTY_GROUND,
        MinorStar.MINOR_STAR_FAILURE,
        MinorStar.MINOR_STAR_FIRE_BURN,
        MinorStar.MINOR_STAR_GROUND_DISASTER,
        MinorStar.MINOR_STAR_HINDER,
        MinorStar.MINOR_STAR_HONOR,
        MinorStar.MINOR_STAR_HONOR2,
        MinorStar.MINOR_STAR_HORSE_CHANGE,
        MinorStar.MINOR_STAR_INVISIBLE_PROBLEM,
        MinorStar.MINOR_STAR_LEFT_SUPPORT,
        MinorStar.MINOR_STAR_RIGHT_SUPPORT,
        MinorStar.MINOR_STAR_SKILL
    ]


# 初始化数据常量
init_data_constants()
