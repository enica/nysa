from typing import Optional
from datetime import datetime, timedelta
from app.fortel.calendar.util.lunar import Lunar
from app.fortel.calendar.util.solar import Solar

class LunarUtil:
    
    # 大写月数
    CHN_NUMBER = ["一", "二", "三", "四", "五", "六", "七", "八", "九", "十", "冬", "腊"]
    
    # 阴历月数大小
    BIG_OR_SMALL = ["大", "小", "大", "小", "大", "小", "大", "大", "小", "大", "小", "大"]
    
    # 日期范围常量
    LUNAR_MIN_DATE = datetime(1900, 1, 1, 0, 0, 0)
    LUNAR_MAX_DATE = datetime(2099, 12, 30, 23, 59, 59)
    SOLAR_MIN_DATE = datetime(1900, 1, 31, 0, 0, 0)
    SOLAR_MAX_DATE = datetime(2099, 12, 31, 23, 59, 59)
    
    # 从1900到2099年的阴历信息
    LUNAR_INFO = [
        0x04bd8, 0x04ae0, 0x0a570, 0x054d5, 0x0d260, 0x0d950, 0x16554, 0x056a0, 0x09ad0, 0x055d2,  # 1900-1909
        0x04ae0, 0x0a5b6, 0x0a4d0, 0x0d250, 0x1d255, 0x0b540, 0x0d6a0, 0x0ada2, 0x095b0, 0x14977,  # 1910-1919
        0x04970, 0x0a4b0, 0x0b4b5, 0x06a50, 0x06d40, 0x1ab54, 0x02b60, 0x09570, 0x052f2, 0x04970,  # 1920-1929
        0x06566, 0x0d4a0, 0x0ea50, 0x06e95, 0x05ad0, 0x02b60, 0x186e3, 0x092e0, 0x1c8d7, 0x0c950,  # 1930-1939
        0x0d4a0, 0x1d8a6, 0x0b550, 0x056a0, 0x1a5b4, 0x025d0, 0x092d0, 0x0d2b2, 0x0a950, 0x0b557,  # 1940-1949
        0x06ca0, 0x0b550, 0x15355, 0x04da0, 0x0a5b0, 0x14573, 0x052b0, 0x0a9a8, 0x0e950, 0x06aa0,  # 1950-1959
        0x0aea6, 0x0ab50, 0x04b60, 0x0aae4, 0x0a570, 0x05260, 0x0f263, 0x0d950, 0x05b57, 0x056a0,  # 1960-1969
        0x096d0, 0x04dd5, 0x04ad0, 0x0a4d0, 0x0d4d4, 0x0d250, 0x0d558, 0x0b540, 0x0b6a0, 0x195a6,  # 1970-1979
        0x095b0, 0x049b0, 0x0a974, 0x0a4b0, 0x0b27a, 0x06a50, 0x06d40, 0x0af46, 0x0ab60, 0x09570,  # 1980-1989
        0x04af5, 0x04970, 0x064b0, 0x074a3, 0x0ea50, 0x06b58, 0x055c0, 0x0ab60, 0x096d5, 0x092e0,  # 1990-1999
        0x0c960, 0x0d954, 0x0d4a0, 0x0da50, 0x07552, 0x056a0, 0x0abb7, 0x025d0, 0x092d0, 0x0cab5,  # 2000-2009
        0x0a950, 0x0b4a0, 0x0baa4, 0x0ad50, 0x055d9, 0x04ba0, 0x0a5b0, 0x15176, 0x052b0, 0x0a930,  # 2010-2019
        0x07954, 0x06aa0, 0x0ad50, 0x05b52, 0x04b60, 0x0a6e6, 0x0a4e0, 0x0d260, 0x0ea65, 0x0d530,  # 2020-2029
        0x05aa0, 0x076a3, 0x096d0, 0x04bdb, 0x04ad0, 0x0a4d0, 0x1d0b6, 0x0d250, 0x0d520, 0x0dd45,  # 2030-2039
        0x0b5a0, 0x056d0, 0x055b2, 0x049b0, 0x0a577, 0x0a4b0, 0x0aa50, 0x1b255, 0x06d20, 0x0ada0,  # 2040-2049
        0x14b63, 0x09370, 0x049f8, 0x04970, 0x064b0, 0x168a6, 0x0ea50, 0x06b20, 0x1a6c4, 0x0aae0,  # 2050-2059
        0x0a2e0, 0x0d2e3, 0x0c960, 0x0d557, 0x0d4a0, 0x0da50, 0x05d55, 0x056a0, 0x0a6d0, 0x055d4,  # 2060-2069
        0x052d0, 0x0a9b8, 0x0a950, 0x0b4a0, 0x0b6a6, 0x0ad50, 0x055a0, 0x0aba4, 0x0a5b0, 0x052b0,  # 2070-2079
        0x0b273, 0x06930, 0x07337, 0x06aa0, 0x0ad50, 0x14b55, 0x04b60, 0x0a570, 0x054e4, 0x0d160,  # 2080-2089
        0x0e968, 0x0d520, 0x0daa0, 0x16aa6, 0x056d0, 0x04ae0, 0x0a9d4, 0x0a2d0, 0x0d150, 0x0f252,  # 2090-2099
        0x0d520
    ]
    
    @staticmethod
    def lunar2solar(year: int, month: int, day: int, is_leap_month: bool) -> Optional[Solar]:
        """阴历转阳历"""
        lunar = Lunar(year, month, day, is_leap_month)
        if not LunarUtil.test_date_input_valid_range(lunar):
            return None
        
        # 数据准备
        total_days = 0  # 该阴历到公历1900年1月31日的总日子数
        
        # 求出该年到春节一月一日的总天数
        leap_month = LunarUtil.leap_month(year)
        # 如果该年存在闰月，且传入的月份在闰月后，先加上一个闰月日子数
        if leap_month > 0 and leap_month < month:
            total_days += LunarUtil.leap_days(year)
        # 如果传入的是闰月，则先加上一个该月非闰月的天数
        elif leap_month == month and is_leap_month:
            total_days += LunarUtil.month_days(year, month)
        # 求出到除本月后，其他先前月份的总日子数
        month_temp = month - 1
        while month_temp > 0:
            total_days += LunarUtil.month_days(year, month_temp)
            month_temp -= 1
        # 加上日子的天数
        total_days += day
        
        # 求出到1900年的己亥年，年的总天数
        year_temp = year - 1
        while year_temp >= 1900:
            total_days += LunarUtil.year_days(year_temp)
            year_temp -= 1
        
        # 计算从1900年1月30日到入参阴历的相对时间
        date_19000130 = datetime(1900, 1, 30, 0, 0, 0)
        solar_date = date_19000130 + timedelta(days=total_days)
        
        return Solar(solar_date.year, solar_date.month, solar_date.day)
    
    @staticmethod
    def solar2lunar(year: int, month: int, day: int) -> Optional[Lunar]:
        """阳历日期转换为阴历日期"""
        solar = Solar(year, month, day)
        if not LunarUtil.test_date_input_valid_range(solar):
            return None
        
        # 数据初始化和准备
        lunar = Lunar()
        mon_cyl = 14
        
        # 求出和1900年1月31日相差的天数
        date_19000131 = datetime(1900, 1, 31, 0, 0, 0)
        date_solar_day = datetime(year, month, day, 0, 0, 0)
        offset = (date_solar_day - date_19000131).days
        
        # 求出农历年份
        i_year = 1900
        while i_year < LunarUtil.LUNAR_MAX_DATE.year and offset > 0:
            days_of_year = LunarUtil.year_days(i_year)
            if offset >= days_of_year:
                offset -= days_of_year
                mon_cyl += 12
            else:
                break
            i_year += 1
        
        lunar.set_year(i_year)
        
        # 计算农历月份，包括是否为闰月
        leap_month = LunarUtil.leap_month(i_year)  # 闰哪个月,1-12
        leap = False
        
        # 用当年的天数offset,逐个减去每月（农历）的天数，求出当天是本月的第几天
        i_month = 1
        while i_month < 13 and offset > 0:
            # 判断是否为闰月
            if leap_month > 0 and i_month == (leap_month + 1) and not leap:
                i_month -= 1
                leap = True
                days_of_month = LunarUtil.leap_days(lunar.get_year())
            else:
                days_of_month = LunarUtil.month_days(lunar.get_year(), i_month)
            
            offset -= days_of_month
            # 解除闰月
            if leap and i_month == (leap_month + 1):
                leap = False
            if not leap:
                mon_cyl += 1
            i_month += 1
        
        # offset为0時，并且刚才计算的月份是闰月，要校正
        if offset == 0 and leap_month > 0 and i_month == leap_month + 1:
            if leap:
                leap = False
            else:
                leap = True
                i_month -= 1
                mon_cyl -= 1
        
        # offset小于0時，也要校正
        if offset < 0:
            offset += days_of_month
            i_month -= 1
            mon_cyl -= 1
        
        # 求出了月日及是否为闰月
        lunar.set_month(i_month)
        lunar.set_day(offset + 1)
        lunar.set_leap(leap)
        return lunar
    
    @staticmethod
    def animals_year(year: int) -> str:
        """传回农历 y年的生肖"""
        animals = ["鼠", "牛", "虎", "兔", "龙", "蛇", "马", "羊", "猴", "鸡", "狗", "猪"]
        return animals[(year - 4) % 12]
    
    @staticmethod
    def cyclical(year: int) -> str:
        """传回干支, 0=甲子"""
        num = year - 1900 + 36
        return LunarUtil.cyclicalm(num)
    
    @staticmethod
    def get_chn_month(month: int) -> str:
        """返回阴历的月份"""
        return LunarUtil.CHN_NUMBER[month - 1]
    
    @staticmethod
    def get_chn_day(day: int) -> str:
        """返回阴历的天"""
        return LunarUtil.get_china_day_string(day)
    
    @staticmethod
    def get_big_or_small(month: int) -> str:
        """返回的月份的大或小"""
        return LunarUtil.BIG_OR_SMALL[month - 1]
    
    @staticmethod
    def get_prev_lunar(year: int, month: int, day: int, is_leap: bool) -> Optional[Lunar]:
        """获取前一天的农历日期"""
        solar_date = LunarUtil.lunar2solar(year, month, day, is_leap)
        if solar_date:
            calendar_ref_day = datetime(solar_date.get_year(), solar_date.get_month(), solar_date.get_day(), 0, 0, 0)
            prev_solar_date = calendar_ref_day - timedelta(days=1)
            prev_lunar_date = LunarUtil.solar2lunar(prev_solar_date.year, prev_solar_date.month, prev_solar_date.day)
            return prev_lunar_date
        return None
    
    @staticmethod
    def get_next_lunar(year: int, month: int, day: int, is_leap: bool) -> Optional[Lunar]:
        """获取后一天的农历日期"""
        solar_date = LunarUtil.lunar2solar(year, month, day, is_leap)
        if solar_date:
            calendar_ref_day = datetime(solar_date.get_year(), solar_date.get_month(), solar_date.get_day(), 0, 0, 0)
            next_solar_date = calendar_ref_day + timedelta(days=1)
            next_lunar_date = LunarUtil.solar2lunar(next_solar_date.year, next_solar_date.month, next_solar_date.day)
            return next_lunar_date
        return None
    
    @staticmethod
    def year_days(yyyy: int) -> int:
        """传回农历 y年的总天数"""
        sum_days = 348
        i = 0x8000
        while i > 0x8:
            if (LunarUtil.LUNAR_INFO[yyyy - 1900] & i) != 0:
                sum_days += 1
            i >>= 1
        return sum_days + LunarUtil.leap_days(yyyy)
    
    @staticmethod
    def leap_days(yyyy: int) -> int:
        """传回农历 y年闰月的天数"""
        if LunarUtil.leap_month(yyyy) != 0:
            if (LunarUtil.LUNAR_INFO[yyyy - 1900] & 0x10000) != 0:
                return 30
            else:
                return 29
        else:
            return 0
    
    @staticmethod
    def leap_month(yyyy: int) -> int:
        """传回农历 y年闰哪个月 1-12 , 没闰传回 0"""
        return int(LunarUtil.LUNAR_INFO[yyyy - 1900] & 0xf)
    
    @staticmethod
    def month_days(y: int, m: int) -> int:
        """传回农历 y年m月的总天数"""
        if (LunarUtil.LUNAR_INFO[y - 1900] & (0x10000 >> m)) == 0:
            return 29
        else:
            return 30
    
    @staticmethod
    def cyclicalm(num: int) -> str:
        """传回干支, 0=甲子"""
        gan = ["甲", "乙", "丙", "丁", "戊", "己", "庚", "辛", "壬", "癸"]
        zhi = ["子", "丑", "寅", "卯", "辰", "巳", "午", "未", "申", "酉", "戌", "亥"]
        return f"{gan[num % 10]}{zhi[num % 12]}"
    
    @staticmethod
    def get_china_day_string(day: int) -> str:
        """将数字日转换为中国日。如21转换为廿一"""
        chinese_ten = ["初", "十", "廿", "三"]
        if day > 30:
            return ""
        if day == 10:
            return "初十"
        if day == 20:
            return "二十"
        n = day % 10 - 1 if day % 10 != 0 else 9
        return f"{chinese_ten[day // 10]}{LunarUtil.CHN_NUMBER[n]}"
    
    @staticmethod
    def test_date_input_valid_range(lunar: Lunar) -> bool:
        """测试日期输入是否在有效范围内"""
        year = lunar.get_year()
        month = lunar.get_month()
        day = lunar.get_day()
        
        if year < LunarUtil.LUNAR_MIN_DATE.year:
            return False
        elif year == LunarUtil.LUNAR_MIN_DATE.year:
            if month < LunarUtil.LUNAR_MIN_DATE.month:
                return False
            elif month == LunarUtil.LUNAR_MIN_DATE.month:
                if day < LunarUtil.LUNAR_MIN_DATE.day:
                    return False
        
        if year > LunarUtil.LUNAR_MAX_DATE.year:
            return False
        elif year == LunarUtil.LUNAR_MAX_DATE.year:
            if month > LunarUtil.LUNAR_MAX_DATE.month:
                return False
            elif month == LunarUtil.LUNAR_MAX_DATE.month:
                if day > LunarUtil.LUNAR_MAX_DATE.day:
                    return False
        
        if not lunar.is_leap() and day > LunarUtil.month_days(year, month):
            return False
        
        if lunar.is_leap() and lunar.get_month() != LunarUtil.leap_month(year):
            return False
        
        if lunar.is_leap() and day > LunarUtil.leap_days(year):
            return False
        
        return True
    
    @staticmethod
    def test_date_input_valid_range(solar: Solar) -> bool:
        """测试日期输入是否在有效范围内"""
        year = solar.get_year()
        month = solar.get_month()
        day = solar.get_day()
        
        month_day_max = [31, 29, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
        if month < 1 or month > 12:
            return False
        if day < 1 or day > month_day_max[month - 1]:
            return False
        if month == 2 and day == 29:
            if not (year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)):
                return False
        
        if year < LunarUtil.SOLAR_MIN_DATE.year:
            return False
        elif year == LunarUtil.SOLAR_MIN_DATE.year:
            if month < LunarUtil.SOLAR_MIN_DATE.month:
                return False
            elif month == LunarUtil.SOLAR_MIN_DATE.month:
                if day < LunarUtil.SOLAR_MIN_DATE.day:
                    return False
        
        if year > LunarUtil.SOLAR_MAX_DATE.year:
            return False
        elif year == LunarUtil.SOLAR_MAX_DATE.year:
            if month > LunarUtil.SOLAR_MAX_DATE.month:
                return False
            elif month == LunarUtil.SOLAR_MAX_DATE.month:
                if day > LunarUtil.SOLAR_MAX_DATE.day:
                    return False
        
        return True
