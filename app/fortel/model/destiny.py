import json
from typing import List, Dict, Optional, Set
from app.fortel.model.data import Data
from app.fortel.model.cell import Cell
from app.fortel.model.sky import Sky
from app.fortel.model.ground import Ground
from app.fortel.model.temple import Temple
from app.fortel.model.star import Star
from app.fortel.model.major_star import MajorStar
from app.fortel.model.minor_star import MinorStar
from app.fortel.model.mini_star import MiniStar
from app.fortel.model.star_reaction import StarReaction
from app.fortel.calendar.util.lunar import Lunar
from app.fortel.calendar.util.lunar_util import LunarUtil
from app.fortel.calendar.util.solar import Solar


class Destiny:
    """命盘类"""
    
    TEN_YEAR_RUNTIME = "TEN_YEAR_RUNTIME"
    YEAR_RUNTIME = "YEAR_RUNTIME"
    MONTH_RUNTIME = "MONTH_RUNTIME"
    DAY_RUNTIME = "DAY_RUNTIME"
    
    def __init__(self, config):
        from app.fortel.destiny.config.config import Config
        self.config = config
        self.shadow_light = Data.ShadowLight.LIGHT if (config.get_year_sky().index % 2 == 0) else Data.ShadowLight.SHADOW
        self.cells = []
        self.star_reaction_map = {}
        self.major_star_energy = {}
        self.minor_stars_energy = {}
        self.destiny_master = None
        self.body_master = None
        self.son_dou = None
        self.path_clockwise = False
        self.ground_to_cell_map = {}
        self.temple_to_cell_map = {}
        self.star_to_cell_map = {}
        self.age_start_indexed_cells = []
        
        # 可四化星集合
        self.ABLE_REACTION_STARS_SET = set([
            MajorStar.MAJOR_STAR_EMPEROR, MajorStar.MAJOR_STAR_COUNSELLOR, MajorStar.MAJOR_STAR_SUN,
            MajorStar.MAJOR_STAR_MONEY, MajorStar.MAJOR_STAR_RECREATION, MajorStar.MAJOR_STAR_HONEST,
            MajorStar.MAJOR_STAR_TREASURY, MajorStar.MAJOR_STAR_MOON, MajorStar.MAJOR_STAR_GREED,
            MajorStar.MAJOR_STAR_MOUTH, MajorStar.MAJOR_STAR_LAW, MajorStar.MAJOR_STAR_SOLDIER,
            MinorStar.MINOR_STAR_CLEVER, MinorStar.MINOR_STAR_SKILL
        ])
        
        self.setup_destiny()
    
    def setup_destiny(self):
        """初始化命盘"""
        from app.fortel.model.destiny_builder import DestinyBuilder
        DestinyBuilder.setup_basic_temple_cells(self.config, self.cells, self.ground_to_cell_map)
        DestinyBuilder.setup_temples(self.config, self.temple_to_cell_map, self.ground_to_cell_map)
        DestinyBuilder.setup_five_element(self)
        DestinyBuilder.setup_age_range(self, self.age_start_indexed_cells)
        DestinyBuilder.setup_major_stars(self, self.star_to_cell_map, self.major_star_energy)
        DestinyBuilder.setup_minor_stars(self, self.star_to_cell_map, self.minor_stars_energy)
        DestinyBuilder.setup_stars(self, self.star_to_cell_map)
        DestinyBuilder.setup_star_reactions(self, self.star_reaction_map)
        DestinyBuilder.setup_browser_cells(self)
        DestinyBuilder.setup_son_dou(self)
        DestinyBuilder.setup_destiny_body_master(self)
        DestinyBuilder.setup_path_clockwise(self)
    
    def get_config(self):
        return self.config
    
    def set_config(self, config):
        self.config = config
    
    def getShadowLight(self) -> Data.ShadowLight:
        return self.shadow_light
    
    def setShadowLight(self, shadow_light: Data.ShadowLight):
        self.shadow_light = shadow_light
    
    def getFiveElement(self) -> Data.FiveElement:
        return self.five_element
    
    def setFiveElement(self, five_element: Data.FiveElement):
        self.five_element = five_element
    
    def getDestinyMaster(self) -> Star:
        return self.destiny_master
    
    def setDestinyMaster(self, destiny_master: Star):
        self.destiny_master = destiny_master
    
    def getBodyMaster(self) -> Star:
        return self.body_master
    
    def setBodyMaster(self, body_master: Star):
        self.body_master = body_master
    
    def getSonDou(self) -> Ground:
        return self.son_dou
    
    def setSonDou(self, son_dou: Ground):
        self.son_dou = son_dou
    
    def isPathClockwise(self) -> bool:
        return self.path_clockwise
    
    def setPathClockwise(self, path_clockwise: bool):
        self.path_clockwise = path_clockwise
    
    def getCells(self) -> List[Cell]:
        return self.cells
    
    def getCellIndex(self, cell: Cell) -> int:
        """获取宫位索引"""
        if cell:
            for i, c in enumerate(self.cells):
                if c.getGround() == cell.getGround():
                    return i
        return -1
    
    def getGroundCell(self, ground: Ground) -> Cell:
        """根据地支获取宫位"""
        return self.ground_to_cell_map.get(ground)
    
    def getTempleCell(self, temple: Temple) -> Cell:
        """根据宫垣获取宫位"""
        return self.temple_to_cell_map.get(temple)
    
    def getStarCell(self, star: Star) -> Cell:
        """根据星曜获取宫位"""
        return self.star_to_cell_map.get(star)
    
    def getStarTemples(self, star: Star) -> List[Temple]:
        """获取星曜所在的宫垣"""
        cell = self.getStarCell(star)
        return cell.temples if cell else []
    
    def getReactionStar(self, star_reaction: StarReaction) -> Star:
        """获取四化星"""
        return self.star_reaction_map.get(star_reaction)
    
    def getReactionCell(self, star_reaction: StarReaction) -> Cell:
        """获取四化星所在的宫位"""
        star = self.getReactionStar(star_reaction)
        return self.getStarCell(star)
    
    def getStarLevel(self, major_star: MajorStar) -> Data.StarEnergyLevel:
        """获取主星能量等级"""
        return self.major_star_energy.get(major_star)
    
    def getStarReactionMap(self) -> Dict[StarReaction, Star]:
        """获取四化星映射"""
        return dict(self.star_reaction_map)
    
    def getMajorStarEnergy(self) -> Dict[MajorStar, Data.StarEnergyLevel]:
        """获取主星能量映射"""
        return dict(self.major_star_energy)
    
    def getMinorStarsEnergy(self) -> Dict[MinorStar, Data.StarEnergyLevel]:
        """获取小星能量映射"""
        return dict(self.minor_stars_energy)
    
    def getAgeStartIndexedCells(self) -> List[Cell]:
        """获取按年龄起始索引的宫位列表"""
        return self.age_start_indexed_cells
    
    def getTenYearRuntimeCellGroundSequence(self) -> List[Ground]:
        """获取十年大运宫位序列"""
        ground_seq = []
        current_cell = self.getTempleCell(Temple.TEMPLE_DESTINY)
        
        # 阳男阴女顺行
        vector = 1 if self.shadow_light == Data.ShadowLight.LIGHT else -1
        vector *= 1 if self.config.getSex() == Data.Sex.M else -1
        direction = Data.Direction.CLOCKWISE if vector == 1 else Data.Direction.ANTICLOCKWISE
        
        for _ in range(Ground.COUNT):
            ground_seq.append(current_cell.getGround())
            if direction == Data.Direction.CLOCKWISE:
                current_cell = current_cell.nextCell
            else:
                current_cell = current_cell.prevCell
        
        return ground_seq
    
    def getRuntimeMinorStarsMap(self, lunar: Lunar) -> Dict[str, Dict[MinorStar, Ground]]:
        """获取运行时小星映射"""
        runtime_minor_star_map = {
            self.TEN_YEAR_RUNTIME: {},
            self.YEAR_RUNTIME: {},
            self.MONTH_RUNTIME: {},
            self.DAY_RUNTIME: {}
        }
        
        ten_year_sky = self.get_ten_year_sky(lunar)  # 十年大运天干
        year_sky = Sky.getByIndex(LunarUtil.mod(lunar.year % 60 - 4, 60) % 10)  # 流年天干
        month_sky = Sky.getByIndex((year_sky.index % 5 + 1) * 2 + (lunar.getEffectiveMonth() - 1) + (1 if lunar.is_leap and lunar.day > 15 else 0))  # 流月天干
        day_sky = None  # 流日天干
        
        # 获取流日天干
        solar_optional = LunarUtil.lunar2Solar(lunar.year, lunar.month, lunar.day, lunar.is_leap)
        if solar_optional:
            solar = solar_optional
            from datetime import datetime, timezone
            solar_date = datetime(solar.year, solar.month, solar.day, 0, 0, 0, tzinfo=timezone.utc)
            ref_solar_date = datetime(1900, 1, 31, 0, 0, 0, tzinfo=timezone.utc)
            dur = solar_date - ref_solar_date
            index = dur.days % 10
            if index > 0:
                day_sky = Sky.getByIndex(index)
        
        runtime_minor_stars = [
            MinorStar.MINOR_STAR_CLOTH, MinorStar.MINOR_STAR_FAILURE,
            MinorStar.MINOR_STAR_HINDER, MinorStar.MINOR_STAR_HONOR, MinorStar.MINOR_STAR_HONOR2,
            MinorStar.MINOR_STAR_CLEVER, MinorStar.MINOR_STAR_SKILL
        ]
        
        for minor_star in runtime_minor_stars:
            if ten_year_sky:
                runtime_minor_star_map[self.TEN_YEAR_RUNTIME][minor_star] = minor_star.getRuntimeGroundBySky(ten_year_sky)
            if year_sky:
                runtime_minor_star_map[self.YEAR_RUNTIME][minor_star] = minor_star.getRuntimeGroundBySky(year_sky)
            if month_sky:
                runtime_minor_star_map[self.MONTH_RUNTIME][minor_star] = minor_star.getRuntimeGroundBySky(month_sky)
            if day_sky:
                runtime_minor_star_map[self.DAY_RUNTIME][minor_star] = minor_star.getRuntimeGroundBySky(day_sky)
        
        return runtime_minor_star_map
    
    def getRuntimeStarReactionMap(self, lunar: Lunar) -> Dict[str, Dict[StarReaction, Star]]:
        """获取运行时四化映射"""
        runtime_star_reaction_map = {
            self.TEN_YEAR_RUNTIME: {},
            self.YEAR_RUNTIME: {},
            self.MONTH_RUNTIME: {},
            self.DAY_RUNTIME: {}
        }
        
        ten_year_sky = self.get_ten_year_sky(lunar)  # 十年大运天干
        year_sky = Sky.getByIndex(LunarUtil.mod(lunar.year % 60 - 4, 60) % 10)  # 流年天干
        month_sky = Sky.getByIndex((year_sky.index % 5 + 1) * 2 + (lunar.month - 1) + (1 if lunar.is_leap and lunar.day > 15 else 0))  # 流月天干
        day_sky = None  # 流日天干
        
        # 获取流日天干
        solar_optional = LunarUtil.lunar2Solar(lunar.year, lunar.month, lunar.day, lunar.is_leap)
        if solar_optional:
            solar = solar_optional
            from datetime import datetime, timezone
            solar_date = datetime(solar.year, solar.month, solar.day, 0, 0, 0, tzinfo=timezone.utc)
            ref_solar_date = datetime(1900, 1, 31, 0, 0, 0, tzinfo=timezone.utc)
            dur = solar_date - ref_solar_date
            index = dur.days % 10
            if index >= 0:
                day_sky = Sky.getByIndex(index)
        
        # 十年大运四化
        if ten_year_sky:
            runtime_map = runtime_star_reaction_map[self.TEN_YEAR_RUNTIME]
            runtime_map[StarReaction.STAR_TO_TREASURE] = StarReaction.getStarReactionTreasureStar(ten_year_sky)
            runtime_map[StarReaction.STAR_TO_POWER] = StarReaction.getStarReactionPowerStar(ten_year_sky)
            runtime_map[StarReaction.STAR_TO_POSITION] = StarReaction.getStarReactionPositionStar(ten_year_sky)
            runtime_map[StarReaction.STAR_TO_PROBLEM] = StarReaction.getStarReactionProblemStar(ten_year_sky)
        
        # 流年四化
        if year_sky:
            runtime_map = runtime_star_reaction_map[self.YEAR_RUNTIME]
            runtime_map[StarReaction.STAR_TO_TREASURE] = StarReaction.getStarReactionTreasureStar(year_sky)
            runtime_map[StarReaction.STAR_TO_POWER] = StarReaction.getStarReactionPowerStar(year_sky)
            runtime_map[StarReaction.STAR_TO_POSITION] = StarReaction.getStarReactionPositionStar(year_sky)
            runtime_map[StarReaction.STAR_TO_PROBLEM] = StarReaction.getStarReactionProblemStar(year_sky)
        
        # 流月四化
        if month_sky:
            runtime_map = runtime_star_reaction_map[self.MONTH_RUNTIME]
            runtime_map[StarReaction.STAR_TO_TREASURE] = StarReaction.getStarReactionTreasureStar(month_sky)
            runtime_map[StarReaction.STAR_TO_POWER] = StarReaction.getStarReactionPowerStar(month_sky)
            runtime_map[StarReaction.STAR_TO_POSITION] = StarReaction.getStarReactionPositionStar(month_sky)
            runtime_map[StarReaction.STAR_TO_PROBLEM] = StarReaction.getStarReactionProblemStar(month_sky)
        
        # 流日四化
        if day_sky:
            runtime_map = runtime_star_reaction_map[self.DAY_RUNTIME]
            runtime_map[StarReaction.STAR_TO_TREASURE] = StarReaction.getStarReactionTreasureStar(day_sky)
            runtime_map[StarReaction.STAR_TO_POWER] = StarReaction.getStarReactionPowerStar(day_sky)
            runtime_map[StarReaction.STAR_TO_POSITION] = StarReaction.getStarReactionPositionStar(day_sky)
            runtime_map[StarReaction.STAR_TO_PROBLEM] = StarReaction.getStarReactionProblemStar(day_sky)
        
        return runtime_star_reaction_map
    
    def getStarReaction(self, star: Star) -> Optional[StarReaction]:
        """获取星曜的四化"""
        if star in self.ABLE_REACTION_STARS_SET:
            for star_reaction, reaction_star in self.star_reaction_map.items():
                if reaction_star == star:
                    return star_reaction
        return None
    
    def get_ten_year_sky(self, lunar: Lunar) -> Optional[Sky]:
        """获取十年大运天干"""
        age = lunar.year - self.config.getBornYear() + 1
        target_cell = None
        for cell in self.age_start_indexed_cells:
            if cell and age <= cell.ageEnd:
                target_cell = cell
                break
        
        if target_cell:
            return target_cell.getSky()
        return None
    
    def toJsonString(self) -> str:
        """转换为JSON字符串"""
        return json.dumps(self, default=lambda o: o.__dict__, ensure_ascii=False, indent=2)
    
    def __str__(self) -> str:
        """字符串表示"""
        return (f"Destiny(config={self.config}, shadowLight={self.shadow_light}, fiveElement={self.five_element}, "
                f"cells={self.cells}, starReactionMap={self.star_reaction_map}, "
                f"majorStarEnergy={self.major_star_energy}, minorStarsEnergy={self.minor_stars_energy}, "
                f"destinyMaster={self.destiny_master}, bodyMaster={self.body_master}, sonDou={self.son_dou}, "
                f"pathClockwise={self.path_clockwise})")
