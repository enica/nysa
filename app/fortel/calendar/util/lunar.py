class Lunar:
    
    def __init__(self, year: int = 0, month: int = 0, day: int = 0, leap: bool = False):
        self.year = year
        self.month = month
        self.day = day
        self.leap = leap
    
    def get_year(self) -> int:
        return self.year
    
    def set_year(self, year: int):
        self.year = year
    
    def get_month(self) -> int:
        return self.month
    
    def get_effective_month(self) -> int:
        return self.month + 1 if (self.leap and self.day > 15) else self.month
    
    def set_month(self, month: int):
        self.month = month
    
    def get_day(self) -> int:
        return self.day
    
    def set_day(self, day: int):
        self.day = day
    
    def is_leap(self) -> bool:
        return self.leap
    
    def set_leap(self, leap: bool):
        self.leap = leap
    
    def __str__(self) -> str:
        from app.fortel.calendar.util.lunar_util import LunarUtil
        cyclical_year = LunarUtil.cyclical(self.year)
        chn_month = LunarUtil.get_chn_month(self.month)
        chn_day = LunarUtil.get_chn_day(self.day)
        leap_str = "闰" if self.leap else ""
        return f"{self.year}({cyclical_year})年{leap_str}{chn_month}月{chn_day}"
    
    def to_string(self, output_year: bool = True, output_month: bool = True, output_day: bool = True) -> str:
        from app.fortel.calendar.util.lunar_util import LunarUtil
        parts = []
        if output_year:
            cyclical_year = LunarUtil.cyclical(self.year)
            parts.append(f"{self.year}({cyclical_year})年")
        if output_month:
            leap_str = "闰" if self.leap else ""
            chn_month = LunarUtil.get_chn_month(self.month)
            parts.append(f"{leap_str}{chn_month}月")
        if output_day:
            chn_day = LunarUtil.get_chn_day(self.day)
            parts.append(chn_day)
        return "".join(parts)
    
    def __hash__(self) -> int:
        prime = 31
        result = 1
        result = prime * result + self.day
        result = prime * result + (1231 if self.leap else 1237)
        result = prime * result + self.month
        result = prime * result + self.year
        return result
    
    def __eq__(self, other: object) -> bool:
        if self is other:
            return True
        if not isinstance(other, Lunar):
            return False
        return (
            self.day == other.day and
            self.leap == other.leap and
            self.month == other.month and
            self.year == other.year
        )
