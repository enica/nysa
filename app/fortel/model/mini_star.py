from app.fortel.model.star import Star


class MiniStar(Star):
    """微型星类"""
    
    MINI_STAR_DOCTOR = ("博士", 0)
    MINI_STAR_STRENGTH = ("力士", 1)
    MINI_STAR_GREEN_DRAGON = ("青龙", 2)
    MINI_STAR_SMALL_LOST = ("小耗", 3)
    MINI_STAR_GENERAL = ("将军", 4)
    MINI_STAR_LETTER_TO_KING = ("奏书", 5)
    MINI_STAR_WRONG_MOUTH = ("蜚廉", 6)
    MINI_STAR_JOY_GOD = ("喜神", 7)
    MINI_STAR_SICK_TICKET = ("病符", 8)
    MINI_STAR_BIG_LOST2 = ("大耗", 9)
    MINI_STAR_ARMY_TRAP = ("伏兵", 10)
    MINI_STAR_GOVERNMENT = ("官府", 11)
    MINI_STAR_YEAR_GOD = ("太岁", 12)
    MINI_STAR_NEGATIVE_MINDSET = ("晦气", 13)
    MINI_STAR_LOST_DOOR = ("丧门", 14)
    MINI_STAR_PENETRATION = ("贯索", 15)
    MINI_STAR_GOVERNMENT_TICKET = ("官符", 16)
    MINI_STAR_SMALL_LOST2 = ("小耗", 17)
    MINI_STAR_AGE_BROKEN = ("岁破", 18)
    MINI_STAR_DRAGON_ETHIC = ("龙德", 19)
    MINI_STAR_WHITE_TIGER = ("白虎", 20)
    MINI_STAR_FATHER_GIFT = ("天德", 21)
    MINI_STAR_PARENT_DIE = ("吊客", 22)
    MINI_STAR_SICK_TICKET2 = ("病符", 23)
    MINI_STAR_GENERAL_STAR = ("将星", 24)
    MINI_STAR_CLIMB_HORSE = ("攀鞍", 25)
    MINI_STAR_AGE_HORSE = ("岁驿", 26)
    MINI_STAR_REST_GOD = ("息神", 27)
    MINI_STAR_MYSTIC = ("华盖", 28)
    MINI_STAR_LITTLE_DISASTER2 = ("劫煞", 29)
    MINI_STAR_DISASTER = ("灾煞", 30)
    MINI_STAR_SKY_DISASTER = ("天煞", 31)
    MINI_STAR_BETRAY = ("指背", 32)
    MINI_STAR_BAD_ROMANCE2 = ("咸池", 33)
    MINI_STAR_MOON_MONSTER = ("月煞", 34)
    MINI_STAR_DEAD_GOD = ("亡神", 35)
    MINI_STAR_SKY_NOBLE = ("天贵", 36)
    MINI_STAR_SKY_HAPPINESS = ("天喜", 37)
    MINI_STAR_SKY_COOK = ("天厨", 38)
    MINI_STAR_SKY_CRY = ("天哭", 39)
    MINI_STAR_SKY_LOST = ("天虚", 40)
    MINI_STAR_DRAGON_SKILL = ("龙池", 41)
    MINI_STAR_PHOENIX_ART = ("凤阁", 42)
    MINI_STAR_RED_MARRIAGE = ("红鸾", 43)
    MINI_STAR_SKY_JOY_REPRODUCTION = ("天喜", 44)
    MINI_STAR_INDEPENDENT = ("孤辰", 45)
    MINI_STAR_SINGLE = ("寡宿", 46)
    MINI_STAR_RESOLVE = ("年解", 47)
    MINI_STAR_BROKEN = ("破碎", 48)
    MINI_STAR_BIG_LOST = ("大耗", 49)
    MINI_STAR_LITTLE_DISASTER = ("小耗", 50)
    MINI_STAR_BAD_ROMANCE = ("咸池", 51)
    MINI_STAR_MOON_ETHIC = ("月德", 52)
    MINI_STAR_GENIUS = ("天才", 53)
    MINI_STAR_LONG_LIFE = ("天寿", 54)
    MINI_STAR_EMPTY_SKY = ("天空", 55)
    MINI_STAR_LAZY_SKY = ("旬空", 56)
    MINI_STAR_LAZY_SKY2 = ("旬空2", 57)
    MINI_STAR_INTERRUPT_SKY = ("截空", 58)
    MINI_STAR_INTERRUPT_SKY2 = ("截空2", 59)
    MINI_STAR_PLATFORM_SUPPORT = ("台辅", 60)
    MINI_STAR_REWARD = ("封诰", 61)
    MINI_STAR_SKY_PUNISHMENT = ("天刑", 62)
    MINI_STAR_SKY_ROMANTIC = ("天姚", 63)
    MINI_STAR_SKY_WITCH = ("天巫", 64)
    MINI_STAR_SKY_MOON = ("天月", 65)
    MINI_STAR_GHOST = ("阴煞", 66)
    MINI_STAR_RESOLVE2 = ("解神", 67)
    MINI_STAR_WRONG_MOUTH2 = ("蜚廉", 68)
    MINI_STAR_THREE_TABLE = ("三台", 69)
    MINI_STAR_EIGHT_SEAT = ("八座", 70)
    MINI_STAR_HOLY_LIGHT = ("恩光", 71)
    MINI_STAR_SKY_PRECIOUS = ("天贵", 72)
    MINI_STAR_ANGEL = ("天使", 73)
    MINI_STAR_SKY_HURT = ("天伤", 74)
    
    def __init__(self, display_name: str, index: int):
        super().__init__(display_name, index)
    
    def getGround(self, destiny) -> 'Ground':
        """获取星曜所在的地支"""
        from app.fortel.model.ground import Ground
        
        # 博士12神
        if self in [MiniStar.MINI_STAR_DOCTOR, MiniStar.MINI_STAR_STRENGTH, MiniStar.MINI_STAR_GREEN_DRAGON,
                    MiniStar.MINI_STAR_SMALL_LOST, MiniStar.MINI_STAR_GENERAL, MiniStar.MINI_STAR_LETTER_TO_KING,
                    MiniStar.MINI_STAR_WRONG_MOUTH, MiniStar.MINI_STAR_JOY_GOD, MiniStar.MINI_STAR_SICK_TICKET,
                    MiniStar.MINI_STAR_BIG_LOST2, MiniStar.MINI_STAR_ARMY_TRAP, MiniStar.MINI_STAR_GOVERNMENT]:
            return Ground.getByIndex((destiny.get_config().get_year_ground().index + self.index) % 12)
        
        # 岁前12神
        elif self in [MiniStar.MINI_STAR_YEAR_GOD, MiniStar.MINI_STAR_NEGATIVE_MINDSET, MiniStar.MINI_STAR_LOST_DOOR,
                      MiniStar.MINI_STAR_PENETRATION, MiniStar.MINI_STAR_GOVERNMENT_TICKET, MiniStar.MINI_STAR_SMALL_LOST2,
                      MiniStar.MINI_STAR_AGE_BROKEN, MiniStar.MINI_STAR_DRAGON_ETHIC, MiniStar.MINI_STAR_WHITE_TIGER,
                      MiniStar.MINI_STAR_FATHER_GIFT, MiniStar.MINI_STAR_PARENT_DIE, MiniStar.MINI_STAR_SICK_TICKET2]:
            return Ground.getByIndex((destiny.get_config().get_year_ground().index + self.index - 12) % 12)
        
        # 将前12神
        elif self in [MiniStar.MINI_STAR_GENERAL_STAR, MiniStar.MINI_STAR_CLIMB_HORSE, MiniStar.MINI_STAR_AGE_HORSE,
                      MiniStar.MINI_STAR_REST_GOD, MiniStar.MINI_STAR_MYSTIC, MiniStar.MINI_STAR_LITTLE_DISASTER2,
                      MiniStar.MINI_STAR_DISASTER, MiniStar.MINI_STAR_SKY_DISASTER, MiniStar.MINI_STAR_BETRAY,
                      MiniStar.MINI_STAR_BAD_ROMANCE2, MiniStar.MINI_STAR_MOON_MONSTER, MiniStar.MINI_STAR_DEAD_GOD]:
            return Ground.getByIndex((destiny.get_config().get_year_ground().index + self.index - 24) % 12)
        
        # 其他微型星
        else:
            return Ground.getByIndex((destiny.get_config().get_year_ground().index + self.index) % 12)
