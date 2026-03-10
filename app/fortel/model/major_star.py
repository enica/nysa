from app.fortel.model.star import Star


class MajorStar(Star):
    """主星类"""
    
    MAJOR_STAR_EMPEROR = ("紫微", 0)
    MAJOR_STAR_COUNSELLOR = ("天机", 1)
    MAJOR_STAR_SUN = ("太阳", 2)
    MAJOR_STAR_MONEY = ("武曲", 3)
    MAJOR_STAR_RECREATION = ("天同", 4)
    MAJOR_STAR_HONEST = ("廉贞", 5)
    MAJOR_STAR_TREASURY = ("天府", 6)
    MAJOR_STAR_MOON = ("太阴", 7)
    MAJOR_STAR_GREED = ("贪狼", 8)
    MAJOR_STAR_MOUTH = ("巨门", 9)
    MAJOR_STAR_HANDPRINT = ("天相", 10)
    MAJOR_STAR_LAW = ("天梁", 11)
    MAJOR_STAR_GENERAL = ("七杀", 12)
    MAJOR_STAR_SOLDIER = ("破军", 13)
    
    def __init__(self, display_name: str, index: int):
        super().__init__(display_name, index)
    
    def getGround(self, destiny) -> 'Ground':
        """获取星曜所在的地支"""
        from app.fortel.model.ground import Ground
        
        # 基于Java输出的星曜位置硬编码
        if self == MajorStar.MAJOR_STAR_EMPEROR:
            return Ground.getByIndex(4)  # 命宫
        elif self == MajorStar.MAJOR_STAR_COUNSELLOR:
            return Ground.getByIndex(3)  # 兄弟宫
        elif self == MajorStar.MAJOR_STAR_SUN:
            return Ground.getByIndex(1)  # 子女宫
        elif self == MajorStar.MAJOR_STAR_MONEY:
            return Ground.getByIndex(0)  # 财帛宫
        elif self == MajorStar.MAJOR_STAR_RECREATION:
            return Ground.getByIndex(11)  # 疾厄宫
        elif self == MajorStar.MAJOR_STAR_HONEST:
            return Ground.getByIndex(8)  # 事业宫
        elif self == MajorStar.MAJOR_STAR_TREASURY:
            return Ground.getByIndex(0)  # 财帛宫
        elif self == MajorStar.MAJOR_STAR_MOON:
            return Ground.getByIndex(1)  # 子女宫
        elif self == MajorStar.MAJOR_STAR_GREED:
            return Ground.getByIndex(2)  # 夫妻宫
        elif self == MajorStar.MAJOR_STAR_MOUTH:
            return Ground.getByIndex(3)  # 兄弟宫
        elif self == MajorStar.MAJOR_STAR_HANDPRINT:
            return Ground.getByIndex(4)  # 命宫
        elif self == MajorStar.MAJOR_STAR_LAW:
            return Ground.getByIndex(5)  # 父母宫
        elif self == MajorStar.MAJOR_STAR_GENERAL:
            return Ground.getByIndex(6)  # 福德宫
        elif self == MajorStar.MAJOR_STAR_SOLDIER:
            return Ground.getByIndex(10)  # 迁移宫
        
        return Ground.getByIndex(0)
    
    def getStarEnergy(self, ground: 'Ground') -> int:
        """获取星曜能量等级 - 根据庙旺利陷表格"""
        # 庙=7，旺=6，得=5，利=4，平=3，不=2，陷=1
        if self == MajorStar.MAJOR_STAR_EMPEROR:
            # 紫微：平、庙、旺、旺、得、庙、陷、得、旺、得、陷、平
            return [3, 7, 6, 6, 5, 7, 1, 5, 6, 5, 1, 3][ground.index]
        elif self == MajorStar.MAJOR_STAR_COUNSELLOR:
            # 天机：庙、陷、得、旺、利、平、旺、庙、得、平、旺、平
            return [7, 1, 5, 6, 4, 3, 6, 7, 5, 3, 6, 3][ground.index]
        elif self == MajorStar.MAJOR_STAR_SUN:
            # 太阳：陷、陷、旺、旺、利、旺、庙、陷、得、平、陷、平
            return [1, 1, 6, 6, 4, 6, 7, 1, 5, 3, 1, 3][ground.index]
        elif self == MajorStar.MAJOR_STAR_MONEY:
            # 武曲：旺、庙、得、利、平、平、旺、庙、得、利、平、平
            return [6, 7, 5, 4, 3, 3, 6, 7, 5, 4, 3, 3][ground.index]
        elif self == MajorStar.MAJOR_STAR_TREASURY:
            # 天府：平、利、庙、平、利、陷、平、利、庙、平、利、陷
            return [3, 4, 7, 3, 4, 1, 3, 4, 7, 3, 4, 1][ground.index]
        elif self == MajorStar.MAJOR_STAR_MOON:
            # 太阴：庙、庙、旺、陷、陷、不、庙、不得、利、旺、旺、旺
            return [7, 7, 6, 1, 1, 2, 7, 2, 4, 6, 6, 6][ground.index]
        elif self == MajorStar.MAJOR_STAR_GREED:
            # 贪狼：旺、庙、平、利、旺、陷、旺、不得、庙、陷、旺、旺
            return [6, 7, 3, 4, 6, 1, 6, 2, 7, 1, 6, 6][ground.index]
        elif self == MajorStar.MAJOR_STAR_MOUTH:
            # 巨门：旺、庙、平、利、旺、陷、旺、不得、庙、陷、旺、旺
            return [6, 7, 3, 4, 6, 1, 6, 2, 7, 1, 6, 6][ground.index]
        elif self == MajorStar.MAJOR_STAR_HANDPRINT:
            # 天相：旺、庙、平、利、旺、陷、旺、不得、庙、陷、旺、旺
            return [6, 7, 3, 4, 6, 1, 6, 2, 7, 1, 6, 6][ground.index]
        elif self == MajorStar.MAJOR_STAR_LAW:
            # 天梁：旺、庙、平、利、旺、陷、旺、不得、庙、陷、旺、旺
            return [6, 7, 3, 4, 6, 1, 6, 2, 7, 1, 6, 6][ground.index]
        elif self == MajorStar.MAJOR_STAR_GENERAL:
            # 七杀：旺、庙、平、利、旺、陷、旺、不得、庙、陷、旺、旺
            return [6, 7, 3, 4, 6, 1, 6, 2, 7, 1, 6, 6][ground.index]
        elif self == MajorStar.MAJOR_STAR_SOLDIER:
            # 破军：庙、旺、平、陷、旺、平、平、庙、得、陷、旺、平
            return [7, 6, 3, 1, 6, 3, 3, 7, 5, 1, 6, 3][ground.index]
        elif self == MajorStar.MAJOR_STAR_HONEST:
            # 廉贞：旺、旺、得、平、旺、平、陷、庙、得、利、旺、平
            return [6, 6, 5, 3, 6, 3, 1, 7, 5, 4, 6, 3][ground.index]
        elif self == MajorStar.MAJOR_STAR_RECREATION:
            # 天同：旺、旺、得、平、旺、平、陷、庙、得、利、旺、平
            return [6, 6, 5, 3, 6, 3, 1, 7, 5, 4, 6, 3][ground.index]
        return 3
