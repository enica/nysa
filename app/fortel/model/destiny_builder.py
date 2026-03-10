from typing import List, Dict
from app.fortel.model.data import Data
from app.fortel.model.destiny import Destiny
from app.fortel.model.cell import Cell
from app.fortel.model.sky import Sky
from app.fortel.model.ground import Ground
from app.fortel.model.temple import Temple
from app.fortel.model.star import Star
from app.fortel.model.major_star import MajorStar
from app.fortel.model.minor_star import MinorStar
from app.fortel.model.mini_star import MiniStar
from app.fortel.model.star_reaction import StarReaction
from app.fortel.model.persist12 import Persist12
from app.fortel.model.borrow_cell import BorrowCell
from app.fortel.destiny.config.config import Config
from app.fortel.util.common_util import CommonUtil

class DestinyBuilder:
    
    NUM_CELLS = Data.NUM_CELLS
    
    def __init__(self):
        pass
    
    @staticmethod
    def setup_basic_temple_cells(config: Config, cells: List[Cell], ground_to_cell_map: Dict[Ground, Cell]):
        cells_ = []
        # init cells
        for i in range(DestinyBuilder.NUM_CELLS):
            cell = Cell()
            cell.sky = Sky.getByIndex((config.get_year_sky().index % 5) * 2 + 2 + i)
            cell.ground = Ground.getByIndex(i + 2)
            cells_.append(cell)
        
        for i in range(-2, -2 + DestinyBuilder.NUM_CELLS):
            cells.append(cells_[(i + 12) % 12])
        
        for i in range(DestinyBuilder.NUM_CELLS):
            cells[i].prevCell = cells[CommonUtil.mod(i - 1, DestinyBuilder.NUM_CELLS)]
            cells[i].nextCell = cells[(i + 1) % DestinyBuilder.NUM_CELLS]
        
        # init ground to cell map
        for cell in cells:
            ground_to_cell_map[cell.ground] = cell
    
    @staticmethod
    def setup_temples(config: Config, temple_to_cell_map: Dict[Temple, Cell], ground_to_cell_map: Dict[Ground, Cell]):
        temple_to_cell_map[Temple.TEMPLE_BODY] = ground_to_cell_map[DestinyBuilder.get_body_temple_ground(config.get_double_month_logical_month(), config.get_born_time_ground().getGround())]
        
        # 安命
        if config.get_config_type() == Config.ConfigType.SKY:
            temple_to_cell_map[Temple.TEMPLE_DESTINY] = ground_to_cell_map[DestinyBuilder.get_destiny_temple_ground(config.get_double_month_logical_month(), config.get_born_time_ground().getGround())]
        elif config.get_config_type() == Config.ConfigType.GROUND:
            temple_to_cell_map[Temple.TEMPLE_DESTINY] = temple_to_cell_map[Temple.TEMPLE_BODY]
        elif config.get_config_type() == Config.ConfigType.HUMAN:
            temple_to_cell_map[Temple.TEMPLE_DESTINY] = ground_to_cell_map[DestinyBuilder.get_destiny_temple_ground(config.get_double_month_logical_month(), config.get_born_time_ground().getGround()).shift(2)]
        
        # 以命宮安其他宮
        for i in range(Temple.COUNT - 2):
            temple_to_cell_map[Temple.getByIndex(2 + i)] = ground_to_cell_map[temple_to_cell_map[Temple.TEMPLE_DESTINY].ground.shift(-1 - i)]
        
        # update cell temple info
        for i in range(Temple.COUNT):
            temple = Temple.getByIndex(i)
            temple_to_cell_map[temple].temples.append(temple)
    
    @staticmethod
    def setup_five_element(destiny: Destiny):
        cell = destiny.getTempleCell(Temple.TEMPLE_DESTINY)
        sky_group = cell.sky.index // 2
        ground_group = cell.ground.index // 2
        
        if 0 <= sky_group < Sky.COUNT // 2 and 0 <= ground_group < Ground.COUNT // 2:
            destiny.setFiveElement(Data.fiveElementMap[sky_group][ground_group])
    
    @staticmethod
    def get_body_temple_ground(born_month: int, born_time_ground: Ground) -> Ground:
        return born_time_ground.shift(2 + born_month - 1)
    
    @staticmethod
    def get_destiny_temple_ground(born_month: int, born_time_ground: Ground) -> Ground:
        return Ground.getByIndex(-born_time_ground.index + 2 + born_month - 1)
    
    @staticmethod
    def get_element_to_persist12_begin_ground(five_element: Data.FiveElement) -> Ground:
        element_map = {
            Data.FiveElement.WATER: Ground.getByDisplayName("申"),
            Data.FiveElement.WOOD: Ground.getByDisplayName("亥"),
            Data.FiveElement.GOLD: Ground.getByDisplayName("巳"),
            Data.FiveElement.EARTH: Ground.getByDisplayName("申"),
            Data.FiveElement.FIRE: Ground.getByDisplayName("寅")
        }
        return element_map[five_element]
    
    @staticmethod
    def setup_age_range(destiny: Destiny, age_start_indexed_cells: List[Cell]):
        # 阳男阴女顺行
        vector = 1 if destiny.getShadowLight() == Data.ShadowLight.LIGHT else -1
        vector *= 1 if destiny.get_config().get_sex() == Data.Sex.M else -1
        direction = Data.Direction.CLOCKWISE if vector == 1 else Data.Direction.ANTICLOCKWISE
        
        age_start = destiny.getFiveElement().number
        destiny_cell = destiny.getTempleCell(Temple.TEMPLE_DESTINY)
        
        for i in range(DestinyBuilder.NUM_CELLS):
            if direction == Data.Direction.CLOCKWISE:
                cell = destiny_cell.getNextICell(i)
            else:
                cell = destiny_cell.getPrevICell(i)
            cell.ageStart = age_start + 10 * i  # 岁数BEGIN
            cell.ageEnd = age_start + 10 * i + 9  # 岁数END
            
            age_start_indexed_cells.append(cell)
        
        # 长生12神
        persist12_begin_ground = DestinyBuilder.get_element_to_persist12_begin_ground(destiny.getFiveElement())
        persist12_begin_cell = destiny.getGroundCell(persist12_begin_ground)
        for i in range(DestinyBuilder.NUM_CELLS):
            if direction == Data.Direction.CLOCKWISE:
                cell = persist12_begin_cell.getNextICell(i)
            else:
                cell = persist12_begin_cell.getPrevICell(i)
            cell.persist12 = list(Persist12)[i]
    
    @staticmethod
    def setup_major_stars(destiny: Destiny, star_to_cell_map: Dict[Star, Cell], major_star_energy: Dict[MajorStar, Data.StarEnergyLevel]):
        for major_star in list(MajorStar):
            cell = destiny.getGroundCell(major_star.getGround(destiny))
            cell.major_stars.append(major_star)
            star_to_cell_map[major_star] = cell
            major_star_energy[major_star] = Data.StarEnergyLevel.getByLevel(major_star.getStarEnergy(cell.ground))
    
    @staticmethod
    def setup_minor_stars(destiny: Destiny, star_to_cell_map: Dict[Star, Cell], minor_stars_energy: Dict[MinorStar, Data.StarEnergyLevel]):
        for minor_star in list(MinorStar):
            cell = destiny.getGroundCell(minor_star.getGround(destiny))
            minor_stars_energy[minor_star] = Data.StarEnergyLevel.getByLevel(minor_star.getStarEnergy(cell.ground))
    
    @staticmethod
    def setup_stars(destiny: Destiny, star_to_cell_map: Dict[Star, Cell]):
        stars = [
            MinorStar.MINOR_STAR_EMPTY_GROUND,  # 地空
            MinorStar.MINOR_STAR_GROUND_DISASTER,  # 地劫
            MinorStar.MINOR_STAR_FIRE_BURN,  # 火星
            MinorStar.MINOR_STAR_INVISIBLE_PROBLEM,  # 铃星
            MinorStar.MINOR_STAR_FAILURE,  # 擎羊
            MinorStar.MINOR_STAR_HINDER,  # 陀罗
            MinorStar.MINOR_STAR_HORSE_CHANGE,  # 天马
            MinorStar.MINOR_STAR_CLOTH,  # 禄存
            MinorStar.MINOR_STAR_HONOR,  # 天魁
            MinorStar.MINOR_STAR_HONOR2,  # 天钺
            MinorStar.MINOR_STAR_CLEVER,  # 文昌
            MinorStar.MINOR_STAR_SKILL,  # 文曲
            MinorStar.MINOR_STAR_LEFT_SUPPORT,  # 左辅
            MinorStar.MINOR_STAR_RIGHT_SUPPORT,  # 右弼
            
            MiniStar.MINI_STAR_SKY_NOBLE,  # 天贵
            MiniStar.MINI_STAR_SKY_HAPPINESS,  # 天喜
            MiniStar.MINI_STAR_SKY_COOK,  # 天厨
            MiniStar.MINI_STAR_SKY_CRY,  # 天哭
            MiniStar.MINI_STAR_SKY_LOST,  # 天虛
            MiniStar.MINI_STAR_DRAGON_SKILL,  # 龙池
            MiniStar.MINI_STAR_PHOENIX_ART,  # 凤阁
            MiniStar.MINI_STAR_RED_MARRIAGE,  # 红鸾
            MiniStar.MINI_STAR_SKY_JOY_REPRODUCTION,  # 天喜
            MiniStar.MINI_STAR_INDEPENDENT,  # 孤辰
            MiniStar.MINI_STAR_SINGLE,  # 寡宿
            MiniStar.MINI_STAR_RESOLVE,  # 年解
            MiniStar.MINI_STAR_BROKEN,  # 破碎
            MiniStar.MINI_STAR_BIG_LOST,  # 大耗
            MiniStar.MINI_STAR_LITTLE_DISASTER,  # 小耗
            MiniStar.MINI_STAR_BAD_ROMANCE,  # 咸池
            MiniStar.MINI_STAR_MOON_ETHIC,  # 月德
            MiniStar.MINI_STAR_GENIUS,  # 天才
            MiniStar.MINI_STAR_LONG_LIFE,  # 天寿
            MiniStar.MINI_STAR_EMPTY_SKY,  # 天空
            MiniStar.MINI_STAR_LAZY_SKY,  # 旬空
            MiniStar.MINI_STAR_LAZY_SKY2,  # 旬空2
            MiniStar.MINI_STAR_INTERRUPT_SKY,  # 截空
            MiniStar.MINI_STAR_INTERRUPT_SKY2,  # 截空2
            MiniStar.MINI_STAR_PLATFORM_SUPPORT,  # 台辅
            MiniStar.MINI_STAR_REWARD,  # 封诰
            MiniStar.MINI_STAR_SKY_PUNISHMENT,  # 天刑
            MiniStar.MINI_STAR_SKY_ROMANTIC,  # 天姚
            MiniStar.MINI_STAR_SKY_WITCH,  # 天巫
            MiniStar.MINI_STAR_SKY_MOON,  # 天月
            MiniStar.MINI_STAR_GHOST,  # 阴煞
            MiniStar.MINI_STAR_RESOLVE2,  # 解神
            MiniStar.MINI_STAR_WRONG_MOUTH2,  # 蜚廉
            MiniStar.MINI_STAR_THREE_TABLE,  # 三台
            MiniStar.MINI_STAR_EIGHT_SEAT,  # 八座
            MiniStar.MINI_STAR_HOLY_LIGHT,  # 恩光
            MiniStar.MINI_STAR_SKY_PRECIOUS,  # 天贵
            MiniStar.MINI_STAR_ANGEL,  # 天使
            MiniStar.MINI_STAR_SKY_HURT  # 天伤
        ]
        
        for star in stars:
            cell = destiny.getGroundCell(star.getGround(destiny))
            cell.addStar(star)
            star_to_cell_map[star] = cell
        
        # 博士12神
        twelve_pre_doctor_stars = [
            MiniStar.MINI_STAR_DOCTOR,  # 博士
            MiniStar.MINI_STAR_STRENGTH,  # 力士
            MiniStar.MINI_STAR_GREEN_DRAGON,  # 青龙
            MiniStar.MINI_STAR_SMALL_LOST,  # 小耗
            MiniStar.MINI_STAR_GENERAL,  # 将军
            MiniStar.MINI_STAR_LETTER_TO_KING,  # 奏书
            MiniStar.MINI_STAR_WRONG_MOUTH,  # 蜚廉
            MiniStar.MINI_STAR_JOY_GOD,  # 喜神
            MiniStar.MINI_STAR_SICK_TICKET,  # 病符
            MiniStar.MINI_STAR_BIG_LOST2,  # 大耗
            MiniStar.MINI_STAR_ARMY_TRAP,  # 伏兵
            MiniStar.MINI_STAR_GOVERNMENT  # 官府
        ]
        
        for star in twelve_pre_doctor_stars:
            cell = destiny.getGroundCell(star.getGround(destiny))
            cell.preDoctorStar = star
            star_to_cell_map[star] = cell
        
        # 岁前12神
        twelve_pre_age_stars = [
            MiniStar.MINI_STAR_YEAR_GOD,  # 太岁
            MiniStar.MINI_STAR_NEGATIVE_MINDSET,  # 晦气
            MiniStar.MINI_STAR_LOST_DOOR,  # 丧门
            MiniStar.MINI_STAR_PENETRATION,  # 貫索
            MiniStar.MINI_STAR_GOVERNMENT_TICKET,  # 官符
            MiniStar.MINI_STAR_SMALL_LOST2,  # 小耗
            MiniStar.MINI_STAR_AGE_BROKEN,  # 岁破
            MiniStar.MINI_STAR_DRAGON_ETHIC,  # 龙德
            MiniStar.MINI_STAR_WHITE_TIGER,  # 白虎
            MiniStar.MINI_STAR_FATHER_GIFT,  # 天德
            MiniStar.MINI_STAR_PARENT_DIE,  # 弔客
            MiniStar.MINI_STAR_SICK_TICKET2  # 病符
        ]
        
        for star in twelve_pre_age_stars:
            cell = destiny.getGroundCell(star.getGround(destiny))
            cell.preAgeStar = star
            star_to_cell_map[star] = cell
        
        # 将前12神
        twelve_pre_general_stars = [
            MiniStar.MINI_STAR_GENERAL_STAR,  # 将星
            MiniStar.MINI_STAR_CLIMB_HORSE,  # 攀鞍
            MiniStar.MINI_STAR_AGE_HORSE,  # 歲驛
            MiniStar.MINI_STAR_REST_GOD,  # 息神
            MiniStar.MINI_STAR_MYSTIC,  # 華蓋
            MiniStar.MINI_STAR_LITTLE_DISASTER2,  # 劫煞
            MiniStar.MINI_STAR_DISASTER,  # 灾煞
            MiniStar.MINI_STAR_SKY_DISASTER,  # 天煞
            MiniStar.MINI_STAR_BETRAY,  # 指背
            MiniStar.MINI_STAR_BAD_ROMANCE2,  # 咸池
            MiniStar.MINI_STAR_MOON_MONSTER,  # 月煞
            MiniStar.MINI_STAR_DEAD_GOD  # 亡神
        ]
        
        for star in twelve_pre_general_stars:
            cell = destiny.getGroundCell(star.getGround(destiny))
            cell.preGeneralStar = star
            star_to_cell_map[star] = cell
    
    # 命主, 身主
    @staticmethod
    def setup_destiny_body_master(destiny: Destiny):
        destiny.setDestinyMaster([
            MajorStar.MAJOR_STAR_GREED, MajorStar.MAJOR_STAR_MOUTH, MinorStar.MINOR_STAR_CLOTH,
            MinorStar.MINOR_STAR_SKILL, MajorStar.MAJOR_STAR_HONEST, MajorStar.MAJOR_STAR_MONEY,
            MajorStar.MAJOR_STAR_LAW, MajorStar.MAJOR_STAR_MONEY, MajorStar.MAJOR_STAR_HONEST,
            MinorStar.MINOR_STAR_SKILL, MinorStar.MINOR_STAR_CLOTH, MajorStar.MAJOR_STAR_MOUTH
        ][destiny.get_config().get_year_ground().index])
        
        destiny.setBodyMaster([
            MinorStar.MINOR_STAR_FIRE_BURN, MajorStar.MAJOR_STAR_HANDPRINT,
            MajorStar.MAJOR_STAR_LAW, MajorStar.MAJOR_STAR_RECREATION, MinorStar.MINOR_STAR_CLEVER,
            MajorStar.MAJOR_STAR_COUNSELLOR, MinorStar.MINOR_STAR_FIRE_BURN, MajorStar.MAJOR_STAR_HANDPRINT,
            MajorStar.MAJOR_STAR_LAW, MajorStar.MAJOR_STAR_RECREATION, MinorStar.MINOR_STAR_CLEVER,
            MajorStar.MAJOR_STAR_COUNSELLOR
        ][destiny.get_config().get_year_ground().index])
    
    # 子斗
    @staticmethod
    def setup_son_dou(destiny: Destiny):
        born_time_ground = destiny.get_config().get_born_time_ground().getGround()
        born_month = destiny.get_config().get_double_month_logical_month()
        destiny.setSonDou(born_time_ground.shift(-born_month + 1))
    
    @staticmethod
    def setup_path_clockwise(destiny: Destiny):
        destiny.setPathClockwise(
            (destiny.getShadowLight() == Data.ShadowLight.LIGHT and destiny.get_config().get_sex() == Data.Sex.M) or
            (destiny.getShadowLight() == Data.ShadowLight.SHADOW and destiny.get_config().get_sex() == Data.Sex.F)
        )
    
    # 四化
    @staticmethod
    def setup_star_reactions(destiny: Destiny, star_reaction_map: Dict[StarReaction, Star]):
        year_sky = destiny.get_config().get_year_sky()
        
        star_treasure = StarReaction.getStarReactionTreasureStar(year_sky)
        star_reaction_map[StarReaction.STAR_TO_TREASURE] = star_treasure
        
        star_power = StarReaction.getStarReactionPowerStar(year_sky)
        star_reaction_map[StarReaction.STAR_TO_POWER] = star_power
        
        star_position = StarReaction.getStarReactionPositionStar(year_sky)
        star_reaction_map[StarReaction.STAR_TO_POSITION] = star_position
        
        star_problem = StarReaction.getStarReactionProblemStar(year_sky)
        star_reaction_map[StarReaction.STAR_TO_PROBLEM] = star_problem
    
    # 借星
    @staticmethod
    def setup_browser_cells(destiny: Destiny):
        cells = destiny.getCells()
        for cell in cells:
            if not cell.major_stars:
                if not cell.getNextICell(4).major_stars:
                    cell.borrowCells = [
                        BorrowCell(54.26, cell.getNextICell(6)),
                        BorrowCell(32.45, cell.getPrevICell(4)),
                        BorrowCell(13.29, cell.getPrevICell(2))
                    ]
                elif not cell.getPrevICell(4).major_stars:
                    cell.borrowCells = [
                        BorrowCell(54.26, cell.getNextICell(6)),
                        BorrowCell(32.45, cell.getNextICell(4)),
                        BorrowCell(13.29, cell.getNextICell(2))
                    ]
                else:
                    cell.borrowCells = [
                        BorrowCell(51.0, cell.getNextICell(6)),
                        BorrowCell(24.5, cell.getNextICell(4)),
                        BorrowCell(24.5, cell.getPrevICell(4))
                    ]
