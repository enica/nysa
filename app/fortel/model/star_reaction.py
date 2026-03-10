from app.fortel.model.star import Star


class StarReaction(Star):
    """星曜四化类"""
    
    STAR_TO_TREASURE = ("禄", 0)
    STAR_TO_POWER = ("权", 1)
    STAR_TO_POSITION = ("科", 2)
    STAR_TO_PROBLEM = ("忌", 3)
    
    def __init__(self, display_name: str, index: int):
        super().__init__(display_name, index)
    
    def getGround(self, destiny) -> 'Ground':
        """获取星曜所在的地支"""
        from app.fortel.model.ground import Ground
        return Ground.getByIndex(0)  # 四化星的地支位置需要根据具体规则计算
    
    @classmethod
    def getStarReactionTreasureStar(cls, sky) -> Star:
        """获取四化禄星"""
        from app.fortel.model.major_star import MajorStar
        from app.fortel.model.minor_star import MinorStar
        
        # 甲
        if sky.index == 0:
            return MajorStar.MAJOR_STAR_GREED
        # 乙
        elif sky.index == 1:
            return MajorStar.MAJOR_STAR_COUNSELLOR
        # 丙
        elif sky.index == 2:
            return MajorStar.MAJOR_STAR_SUN
        # 丁
        elif sky.index == 3:
            return MajorStar.MAJOR_STAR_RECREATION
        # 戊
        elif sky.index == 4:
            return MajorStar.MAJOR_STAR_HONEST
        # 己
        elif sky.index == 5:
            return MajorStar.MAJOR_STAR_TREASURY
        # 庚
        elif sky.index == 6:
            return MajorStar.MAJOR_STAR_MOON
        # 辛
        elif sky.index == 7:
            return MinorStar.MINOR_STAR_SKILL
        # 壬
        elif sky.index == 8:
            return MajorStar.MAJOR_STAR_LAW
        # 癸
        elif sky.index == 9:
            return MajorStar.MAJOR_STAR_SOLDIER
        
        return MajorStar.MAJOR_STAR_EMPEROR
    
    @classmethod
    def getStarReactionPowerStar(cls, sky) -> Star:
        """获取四化权星"""
        from app.fortel.model.major_star import MajorStar
        
        # 甲
        if sky.index == 0:
            return MajorStar.MAJOR_STAR_EMPEROR
        # 乙
        elif sky.index == 1:
            return MajorStar.MAJOR_STAR_MOON
        # 丙
        elif sky.index == 2:
            return MajorStar.MAJOR_STAR_HONEST
        # 丁
        elif sky.index == 3:
            return MajorStar.MAJOR_STAR_HONEST
        # 戊
        elif sky.index == 4:
            return MajorStar.MAJOR_STAR_EMPEROR
        # 己
        elif sky.index == 5:
            return MajorStar.MAJOR_STAR_COUNSELLOR
        # 庚
        elif sky.index == 6:
            return MajorStar.MAJOR_STAR_GREED
        # 辛
        elif sky.index == 7:
            return MajorStar.MAJOR_STAR_MOON
        # 壬
        elif sky.index == 8:
            return MajorStar.MAJOR_STAR_COUNSELLOR
        # 癸
        elif sky.index == 9:
            return MajorStar.MAJOR_STAR_SUN
        
        return MajorStar.MAJOR_STAR_EMPEROR
    
    @classmethod
    def getStarReactionPositionStar(cls, sky) -> Star:
        """获取四化科星"""
        from app.fortel.model.major_star import MajorStar
        from app.fortel.model.minor_star import MinorStar
        
        # 甲
        if sky.index == 0:
            return MinorStar.MINOR_STAR_SKILL
        # 乙
        elif sky.index == 1:
            return MajorStar.MAJOR_STAR_HONEST
        # 丙
        elif sky.index == 2:
            return MajorStar.MAJOR_STAR_LAW
        # 丁
        elif sky.index == 3:
            return MinorStar.MINOR_STAR_CLEVER
        # 戊
        elif sky.index == 4:
            return MajorStar.MAJOR_STAR_LAW
        # 己
        elif sky.index == 5:
            return MajorStar.MAJOR_STAR_RECREATION
        # 庚
        elif sky.index == 6:
            return MajorStar.MAJOR_STAR_SOLDIER
        # 辛
        elif sky.index == 7:
            return MajorStar.MAJOR_STAR_TREASURY
        # 壬
        elif sky.index == 8:
            return MajorStar.MAJOR_STAR_RECREATION
        # 癸
        elif sky.index == 9:
            return MajorStar.MAJOR_STAR_COUNSELLOR
        
        return MajorStar.MAJOR_STAR_EMPEROR
    
    @classmethod
    def getStarReactionProblemStar(cls, sky) -> Star:
        """获取四化忌星"""
        from app.fortel.model.major_star import MajorStar
        
        # 甲
        if sky.index == 0:
            return MajorStar.MAJOR_STAR_MONEY
        # 乙
        elif sky.index == 1:
            return MajorStar.MAJOR_STAR_MOUTH
        # 丙
        elif sky.index == 2:
            return MajorStar.MAJOR_STAR_MONEY
        # 丁
        elif sky.index == 3:
            return MajorStar.MAJOR_STAR_HONEST
        # 戊
        elif sky.index == 4:
            return MajorStar.MAJOR_STAR_MONEY
        # 己
        elif sky.index == 5:
            return MajorStar.MAJOR_STAR_MOUTH
        # 庚
        elif sky.index == 6:
            return MajorStar.MAJOR_STAR_SOLDIER
        # 辛
        elif sky.index == 7:
            return MajorStar.MAJOR_STAR_MOON
        # 壬
        elif sky.index == 8:
            return MajorStar.MAJOR_STAR_MONEY
        # 癸
        elif sky.index == 9:
            return MajorStar.MAJOR_STAR_COUNSELLOR
        
        return MajorStar.MAJOR_STAR_EMPEROR
