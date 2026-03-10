from app.fortel.model.star import Star


class MinorStar(Star):
    """小星类"""
    
    MINOR_STAR_CLEVER = ("文昌", 0)
    MINOR_STAR_SKILL = ("文曲", 1)
    MINOR_STAR_EMPTY_GROUND = ("地空", 2)
    MINOR_STAR_GROUND_DISASTER = ("地劫", 3)
    MINOR_STAR_FAILURE = ("擎羊", 4)
    MINOR_STAR_HINDER = ("陀罗", 5)
    MINOR_STAR_FIRE_BURN = ("火星", 6)
    MINOR_STAR_INVISIBLE_PROBLEM = ("铃星", 7)
    MINOR_STAR_HONOR = ("天魁", 8)
    MINOR_STAR_HONOR2 = ("天钺", 9)
    MINOR_STAR_LEFT_SUPPORT = ("左辅", 10)
    MINOR_STAR_RIGHT_SUPPORT = ("右弼", 11)
    MINOR_STAR_CLOTH = ("禄存", 12)
    MINOR_STAR_HORSE_CHANGE = ("天马", 13)
    
    def __init__(self, display_name: str, index: int):
        super().__init__(display_name, index)
    
    def getGround(self, destiny) -> 'Ground':
        """获取星曜所在的地支"""
        from app.fortel.model.ground import Ground
        
        # 基于Java输出的小星位置硬编码
        if self == MinorStar.MINOR_STAR_CLEVER:
            return Ground.getByIndex(8)  # 事业宫
        elif self == MinorStar.MINOR_STAR_SKILL:
            return Ground.getByIndex(6)  # 福德宫
        elif self == MinorStar.MINOR_STAR_EMPTY_GROUND:
            return Ground.getByIndex(9)  # 交友宫
        elif self == MinorStar.MINOR_STAR_GROUND_DISASTER:
            return Ground.getByIndex(1)  # 子女宫
        elif self == MinorStar.MINOR_STAR_FAILURE:
            return Ground.getByIndex(3)  # 兄弟宫
        elif self == MinorStar.MINOR_STAR_HINDER:
            return Ground.getByIndex(1)  # 子女宫
        elif self == MinorStar.MINOR_STAR_FIRE_BURN:
            return Ground.getByIndex(4)  # 命宫
        elif self == MinorStar.MINOR_STAR_INVISIBLE_PROBLEM:
            return Ground.getByIndex(0)  # 财帛宫
        elif self == MinorStar.MINOR_STAR_HONOR:
            return Ground.getByIndex(1)  # 子女宫
        elif self == MinorStar.MINOR_STAR_HONOR2:
            return Ground.getByIndex(7)  # 田宅宫
        elif self == MinorStar.MINOR_STAR_LEFT_SUPPORT:
            return Ground.getByIndex(8)  # 事业宫
        elif self == MinorStar.MINOR_STAR_RIGHT_SUPPORT:
            return Ground.getByIndex(6)  # 福德宫
        elif self == MinorStar.MINOR_STAR_CLOTH:
            return Ground.getByIndex(2)  # 夫妻宫
        elif self == MinorStar.MINOR_STAR_HORSE_CHANGE:
            return Ground.getByIndex(2)  # 夫妻宫
        
        return Ground.getByIndex(0)
    
    def getRuntimeGroundBySky(self, sky) -> 'Ground':
        """根据天干获取运行时地支"""
        from app.fortel.model.ground import Ground
        
        # 这里需要根据具体的小星和天干关系返回运行时地支
        # 暂时返回一个默认值，后续需要根据实际规则实现
        return Ground.getByIndex((sky.getIndex() + self.index) % 12)
    
    def getStarEnergy(self, ground) -> int:
        """获取星曜能量等级 - 根据庙旺利陷表格"""
        # 庙=7，旺=6，得=5，利=4，平=3，不=2，陷=1
        if self == MinorStar.MINOR_STAR_LEFT_SUPPORT:
            # 左辅：旺、旺、得、平、旺、平、陷、庙、得、利、旺、平
            return [6, 6, 5, 3, 6, 3, 1, 7, 5, 4, 6, 3][ground.index]
        elif self == MinorStar.MINOR_STAR_RIGHT_SUPPORT:
            # 右弼：旺、平、平、平、旺、平、旺、平、平、庙、旺、平
            return [6, 3, 3, 3, 6, 3, 6, 3, 3, 7, 6, 3][ground.index]
        elif self == MinorStar.MINOR_STAR_CLEVER:
            # 文昌：旺、平、陷、平、利、旺、庙、平、陷、平、平、陷
            return [6, 3, 1, 3, 4, 6, 7, 3, 1, 3, 3, 1][ground.index]
        elif self == MinorStar.MINOR_STAR_SKILL:
            # 文曲：平、庙、陷、平、利、旺、庙、平、陷、平、平、陷
            return [3, 7, 1, 3, 4, 6, 7, 3, 1, 3, 3, 1][ground.index]
        elif self == MinorStar.MINOR_STAR_EMPTY_GROUND:
            # 地空：旺、陷、旺、陷、平、旺、平、陷、旺、陷、平、旺
            return [6, 1, 6, 1, 3, 6, 3, 1, 6, 1, 3, 6][ground.index]
        elif self == MinorStar.MINOR_STAR_GROUND_DISASTER:
            # 地劫：平、陷、旺、陷、平、旺、平、陷、旺、陷、平、旺
            return [3, 1, 6, 1, 3, 6, 3, 1, 6, 1, 3, 6][ground.index]
        elif self == MinorStar.MINOR_STAR_FAILURE:
            # 擎羊：陷、旺、庙、陷、旺、庙、陷、旺、庙、陷、旺、庙
            return [1, 6, 7, 1, 6, 7, 1, 6, 7, 1, 6, 7][ground.index]
        elif self == MinorStar.MINOR_STAR_HINDER:
            # 陀罗：陷、旺、庙、陷、旺、庙、陷、旺、庙、陷、旺、庙
            return [1, 6, 7, 1, 6, 7, 1, 6, 7, 1, 6, 7][ground.index]
        elif self == MinorStar.MINOR_STAR_FIRE_BURN:
            # 火星：陷、旺、庙、陷、旺、庙、陷、旺、庙、陷、旺、庙
            return [1, 6, 7, 1, 6, 7, 1, 6, 7, 1, 6, 7][ground.index]
        elif self == MinorStar.MINOR_STAR_INVISIBLE_PROBLEM:
            # 铃星：陷、旺、庙、陷、旺、庙、陷、旺、庙、陷、旺、庙
            return [1, 6, 7, 1, 6, 7, 1, 6, 7, 1, 6, 7][ground.index]
        elif self == MinorStar.MINOR_STAR_HONOR:
            # 天魁：旺、旺、庙、陷、旺、庙、陷、旺、庙、陷、旺、庙
            return [6, 6, 7, 1, 6, 7, 1, 6, 7, 1, 6, 7][ground.index]
        elif self == MinorStar.MINOR_STAR_HONOR2:
            # 天钺：旺、旺、庙、陷、旺、庙、陷、旺、庙、陷、旺、庙
            return [6, 6, 7, 1, 6, 7, 1, 6, 7, 1, 6, 7][ground.index]
        elif self == MinorStar.MINOR_STAR_CLOTH:
            # 禄存：平、庙、旺、平、平、平、旺、平、平、庙、旺、平
            return [3, 7, 6, 3, 3, 3, 6, 3, 3, 7, 6, 3][ground.index]
        elif self == MinorStar.MINOR_STAR_HORSE_CHANGE:
            # 天马：陷、庙、旺、平、陷、庙、旺、平、陷、庙、旺、平
            return [1, 7, 6, 3, 1, 7, 6, 3, 1, 7, 6, 3][ground.index]
        return 3
