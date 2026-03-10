from typing import Optional, List
from enum import Enum
from app.fortel.model.sky import Sky
from app.fortel.model.ground import Ground
from app.fortel.model.data import Data
from app.fortel.model.major_star import MajorStar
from app.fortel.model.destiny import Destiny
from app.fortel.model.temple import Temple
from app.fortel.util.common_util import CommonUtil

class Config:
    
    class ConfigType(Enum):
        GROUND = ("地盘", "(出生時間為該時辰頭15分鐘)", "00", "15")
        SKY = ("天盘", "(出生時間為該時辰15分至1小時45分之間)", "15", "45")
        HUMAN = ("人盘", "(出生時間為該時辰最尾15分鐘)", "45", "00")
        
        def __init__(self, display_name, remarks, start_minute, end_minute):
            self.display_name = display_name
            self.remarks = remarks
            self.start_minute = start_minute
            self.end_minute = end_minute
        
        def get_display_name(self):
            return self.display_name
        
        def get_remarks(self):
            return self.remarks
        
        def get_start_minute(self):
            return self.start_minute
        
        def get_end_minute(self):
            return self.end_minute
        
        @classmethod
        def get_by_name(cls, name: str) -> Optional['ConfigType']:
            if name:
                for config_type in cls:
                    if config_type.name.lower() == name.lower():
                        return config_type
            return None
    
    def __init__(self, config_type: Optional[ConfigType] = None, sex: Optional[Data.Sex] = None, 
                 born_year: int = 0, born_month: int = 0, born_day: int = 0, 
                 is_double_month: bool = False, year_sky: Optional[Sky] = None, 
                 year_ground: Optional[Ground] = None, month_sky: Optional[Sky] = None, 
                 month_ground: Optional[Ground] = None, day_sky: Optional[Sky] = None, 
                 day_ground: Optional[Ground] = None, born_time_ground: Optional[Data.GroundTime] = None):
        self.config_type = config_type
        self.sex = sex
        self.year_sky = year_sky
        self.year_ground = year_ground
        self.month_sky = month_sky
        self.month_ground = month_ground
        self.day_sky = day_sky
        self.day_ground = day_ground
        self.born_year = born_year
        self.born_month = born_month
        self.born_day = born_day
        self.born_time_ground = born_time_ground
        self.is_double_month = is_double_month
        
        # 如果没有提供年天干地支，自动计算
        if born_year > 0 and not (year_sky and year_ground):
            self.setup_year_sky_ground()
    
    def to_short_string(self) -> str:
        # 这里需要实现农历日期的转换，暂时返回占位符
        lunar_str = f"{self.born_year}年{self.born_month}月{self.born_day}日"
        if self.is_double_month:
            lunar_str = f"{self.born_year}年闰{self.born_month}月{self.born_day}日"
        return f"{lunar_str}，{self.born_time_ground.get_display_name()}時{self.config_type.get_display_name()}{self.sex.get_display_name()}"
    
    def get_born_time_description(self) -> str:
        if self.config_type == Config.ConfigType.GROUND:
            start_hour = self.born_time_ground.get_start_hour()
            return f"{start_hour:02d}:00-{start_hour:02d}:15"
        elif self.config_type == Config.ConfigType.SKY:
            start_hour = self.born_time_ground.get_start_hour()
            end_hour = self.born_time_ground.get_end_hour()
            return f"{start_hour:02d}:15-{end_hour-1:02d}:45"
        elif self.config_type == Config.ConfigType.HUMAN:
            end_hour = self.born_time_ground.get_end_hour()
            return f"{end_hour-1:02d}:45-{end_hour:02d}:00"
        return ""
    
    def to_short_string_with_time(self) -> str:
        # 这里需要实现农历日期的转换，暂时返回占位符
        lunar_str = f"{self.born_year}年{self.born_month}月{self.born_day}日"
        if self.is_double_month:
            lunar_str = f"{self.born_year}年闰{self.born_month}月{self.born_day}日"
        return f"{lunar_str}，{self.born_time_ground.get_display_name()}時{self.config_type.get_display_name()}{self.sex.get_display_name()} ({self.get_born_time_description()})"
    
    def to_date_short_string(self) -> str:
        # 这里需要实现农历日期的转换，暂时返回占位符
        lunar_str = f"{self.born_year}年{self.born_month}月{self.born_day}日"
        if self.is_double_month:
            lunar_str = f"{self.born_year}年闰{self.born_month}月{self.born_day}日"
        return f"{lunar_str}{self.sex.get_display_name()}"
    
    def get_basic_destiny_type(self) -> int:
        destiny = Destiny(self)
        return MajorStar.MAJOR_STAR_EMPEROR.get_ground(destiny).get_index() + 1
    
    def setup_year_sky_ground(self):
        year_seq = CommonUtil.mod(self.born_year % 60 - 4, 60)
        self.year_sky = Sky.getByIndex(year_seq % 10)
        self.year_ground = Ground.getByIndex(year_seq % 12)
    
    def get_config_type(self) -> ConfigType:
        return self.config_type
    
    def set_config_type(self, config_type: ConfigType):
        self.config_type = config_type
    
    def get_sex(self) -> Data.Sex:
        return self.sex
    
    def set_sex(self, sex: Data.Sex):
        self.sex = sex
    
    def get_born_year(self) -> int:
        return self.born_year
    
    def set_born_year(self, born_year: int):
        self.born_year = born_year
        self.setup_year_sky_ground()
    
    def get_year_sky(self) -> Sky:
        return self.year_sky
    
    def set_year_sky(self, year_sky: Sky):
        self.year_sky = year_sky
    
    def get_year_ground(self) -> Ground:
        return self.year_ground
    
    def set_year_ground(self, year_ground: Ground):
        self.year_ground = year_ground
    
    def get_month_sky(self) -> Sky:
        return self.month_sky
    
    def set_month_sky(self, month_sky: Sky):
        self.month_sky = month_sky
    
    def get_month_ground(self) -> Ground:
        return self.month_ground
    
    def set_month_ground(self, month_ground: Ground):
        self.month_ground = month_ground
    
    def get_day_sky(self) -> Sky:
        return self.day_sky
    
    def set_day_sky(self, day_sky: Sky):
        self.day_sky = day_sky
    
    def get_day_ground(self) -> Ground:
        return self.day_ground
    
    def set_day_ground(self, day_ground: Ground):
        self.day_ground = day_ground
    
    def get_born_month(self) -> int:
        return self.born_month
    
    def get_double_month_logical_month(self) -> int:
        if self.is_double_month and self.born_day > 15:
            return self.born_month + 1
        else:
            return self.born_month
    
    def set_born_month(self, born_month: int):
        self.born_month = born_month
    
    def get_born_day(self) -> int:
        return self.born_day
    
    def set_born_day(self, born_day: int):
        self.born_day = born_day
    
    def get_born_time_ground(self) -> Data.GroundTime:
        return self.born_time_ground
    
    def set_born_time_ground(self, born_time_ground: Data.GroundTime):
        self.born_time_ground = born_time_ground
    
    def is_double_month(self) -> bool:
        return self.is_double_month
    
    def set_double_month(self, is_double_month: bool):
        self.is_double_month = is_double_month
    
    def clone(self) -> 'Config':
        # 实现克隆方法
        return Config(
            self.config_type,
            self.sex,
            self.born_year,
            self.born_month,
            self.born_day,
            self.is_double_month,
            self.year_sky,
            self.year_ground,
            self.month_sky,
            self.month_ground,
            self.day_sky,
            self.day_ground,
            self.born_time_ground
        )
    
    def get_prev_config(self) -> Optional['Config']:
        new_config = self.clone()
        
        if self.config_type == Config.ConfigType.GROUND:
            new_config.set_config_type(Config.ConfigType.HUMAN)
            new_config.set_born_time_ground(self.born_time_ground.shift(-1))
            if self.born_time_ground == Data.GroundTime.GROUND_0:
                if self.born_day == 1:
                    # 这里需要实现获取前一天农历日期的逻辑
                    # 暂时返回None
                    return None
                else:
                    new_config.set_born_day(self.born_day - 1)
        elif self.config_type == Config.ConfigType.SKY:
            new_config.set_config_type(Config.ConfigType.GROUND)
        elif self.config_type == Config.ConfigType.HUMAN:
            new_config.set_config_type(Config.ConfigType.SKY)
        
        if Config.test_config_date_in_range(new_config):
            return new_config
        else:
            return None
    
    def get_next_config(self) -> Optional['Config']:
        new_config = self.clone()
        
        if self.config_type == Config.ConfigType.GROUND:
            new_config.set_config_type(Config.ConfigType.SKY)
        elif self.config_type == Config.ConfigType.SKY:
            new_config.set_config_type(Config.ConfigType.HUMAN)
        elif self.config_type == Config.ConfigType.HUMAN:
            new_config.set_config_type(Config.ConfigType.GROUND)
            new_config.set_born_time_ground(self.born_time_ground.shift(1))
            
            if self.born_time_ground == Data.GroundTime.GROUND_12:
                # 这里需要实现获取后一天农历日期的逻辑
                # 暂时返回None
                return None
        
        if Config.test_config_date_in_range(new_config):
            return new_config
        else:
            return None
    
    def get_prev_day_config(self) -> Optional['Config']:
        new_config = self.clone()
        # 这里需要实现获取前一天农历日期的逻辑
        # 暂时返回None
        return None
    
    def get_next_day_config(self) -> Optional['Config']:
        new_config = self.clone()
        # 这里需要实现获取后一天农历日期的逻辑
        # 暂时返回None
        return None
    
    def find_prev_config_filter_by_major(self, target: MajorStar) -> Optional['Config']:
        temp = self.get_prev_config()
        if not temp:
            return None
        
        found = False
        while not found:
            destiny = Destiny(temp)
            major_stars = destiny.get_temple_cell(Temple.TEMPLE_DESTINY).get_major_stars()
            if major_stars:
                for major_star in major_stars:
                    if major_star == target:
                        found = True
                        return temp
            else:
                major_stars = destiny.get_temple_cell(Temple.TEMPLE_MOVE).get_major_stars()
                for major_star in major_stars:
                    if major_star == target:
                        found = True
                        return temp
            
            temp = temp.get_prev_config()
            if not temp or not Config.test_config_date_in_range(temp):
                return None
        
        return None
    
    def find_next_config_filter_by_major(self, target: MajorStar) -> Optional['Config']:
        temp = self.get_next_config()
        if not temp:
            return None
        
        found = False
        while not found:
            destiny = Destiny(temp)
            major_stars = destiny.get_temple_cell(Temple.TEMPLE_DESTINY).get_major_stars()
            if major_stars:
                for major_star in major_stars:
                    if major_star == target:
                        found = True
                        return temp
            else:
                major_stars = destiny.get_temple_cell(Temple.TEMPLE_MOVE).get_major_stars()
                for major_star in major_stars:
                    if major_star == target:
                        found = True
                        return temp
            
            temp = temp.get_next_config()
            if not temp or not Config.test_config_date_in_range(temp):
                return None
        
        return None
    
    @staticmethod
    def test_config_date_in_range(config: 'Config') -> bool:
        # 这里需要实现日期范围测试的逻辑
        # 暂时返回True
        return True
    
    def __hash__(self) -> int:
        result = 1
        prime = 31
        result = prime * result + self.born_day
        result = prime * result + self.born_month
        result = prime * result + (0 if self.born_time_ground is None else hash(self.born_time_ground))
        result = prime * result + self.born_year
        result = prime * result + (0 if self.config_type is None else hash(self.config_type))
        result = prime * result + (0 if self.day_ground is None else hash(self.day_ground))
        result = prime * result + (0 if self.day_sky is None else hash(self.day_sky))
        result = prime * result + (1231 if self.is_double_month else 1237)
        result = prime * result + (0 if self.month_ground is None else hash(self.month_ground))
        result = prime * result + (0 if self.month_sky is None else hash(self.month_sky))
        result = prime * result + (0 if self.sex is None else hash(self.sex))
        result = prime * result + (0 if self.year_ground is None else hash(self.year_ground))
        result = prime * result + (0 if self.year_sky is None else hash(self.year_sky))
        return result
    
    def __eq__(self, other: object) -> bool:
        if self is other:
            return True
        if not isinstance(other, Config):
            return False
        return (
            self.born_day == other.born_day and
            self.born_month == other.born_month and
            self.born_time_ground == other.born_time_ground and
            self.born_year == other.born_year and
            self.config_type == other.config_type and
            self.day_ground == other.day_ground and
            self.day_sky == other.day_sky and
            self.is_double_month == other.is_double_month and
            self.month_ground == other.month_ground and
            self.month_sky == other.month_sky and
            self.sex == other.sex and
            self.year_ground == other.year_ground and
            self.year_sky == other.year_sky
        )
