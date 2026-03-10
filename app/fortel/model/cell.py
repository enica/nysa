from typing import List, Optional, TYPE_CHECKING
from app.fortel.model.sky import Sky
from app.fortel.model.ground import Ground
from app.fortel.model.temple import Temple
from app.fortel.model.star import Star
from app.fortel.model.major_star import MajorStar
from app.fortel.model.minor_star import MinorStar
from app.fortel.model.mini_star import MiniStar
from app.fortel.model.persist12 import Persist12

if TYPE_CHECKING:
    from app.fortel.model.borrow_cell import BorrowCell


class Cell:
    """宫位类"""
    
    def __init__(self):
        self.sky = None
        self.ground = None
        self.temples = []
        self.major_stars = []
        self.minor_stars = []
        self.mini_stars = []
        self.pre_general_star = None
        self.pre_age_star = None
        self.pre_doctor_star = None
        self.age_start = 0
        self.age_end = 0
        self.persist12 = None
        self.metadata = {}
        self.prev_cell = None
        self.next_cell = None
        self.borrow_cells = []
    
    @property
    def sky(self) -> Sky:
        return self._sky
    
    @sky.setter
    def sky(self, value: Sky):
        self._sky = value
    
    @property
    def ground(self) -> Ground:
        return self._ground
    
    @ground.setter
    def ground(self, value: Ground):
        self._ground = value
    
    @property
    def temples(self) -> List[Temple]:
        return self._temples
    
    @temples.setter
    def temples(self, value: List[Temple]):
        self._temples = value
    
    @property
    def majorStars(self) -> List[MajorStar]:
        return self.major_stars
    
    @property
    def minorStars(self) -> List[MinorStar]:
        return self.minor_stars
    
    @property
    def miniStars(self) -> List[MiniStar]:
        return self.mini_stars
    
    @property
    def preGeneralStar(self) -> MiniStar:
        return self.pre_general_star
    
    @preGeneralStar.setter
    def preGeneralStar(self, value: MiniStar):
        self.pre_general_star = value
    
    @property
    def preAgeStar(self) -> MiniStar:
        return self.pre_age_star
    
    @preAgeStar.setter
    def preAgeStar(self, value: MiniStar):
        self.pre_age_star = value
    
    @property
    def preDoctorStar(self) -> MiniStar:
        return self.pre_doctor_star
    
    @preDoctorStar.setter
    def preDoctorStar(self, value: MiniStar):
        self.pre_doctor_star = value
    
    @property
    def ageStart(self) -> int:
        return self.age_start
    
    @ageStart.setter
    def ageStart(self, value: int):
        self.age_start = value
    
    @property
    def ageEnd(self) -> int:
        return self.age_end
    
    @ageEnd.setter
    def ageEnd(self, value: int):
        self.age_end = value
    
    @property
    def persist12(self) -> Persist12:
        return self._persist12
    
    @persist12.setter
    def persist12(self, value: Persist12):
        self._persist12 = value
    
    @property
    def metadata(self) -> dict:
        return self._metadata
    
    @metadata.setter
    def metadata(self, value: dict):
        self._metadata = value
    
    @property
    def prevCell(self) -> 'Cell':
        return self.prev_cell
    
    @prevCell.setter
    def prevCell(self, value: 'Cell'):
        self.prev_cell = value
    
    @property
    def nextCell(self) -> 'Cell':
        return self.next_cell
    
    @nextCell.setter
    def nextCell(self, value: 'Cell'):
        self.next_cell = value
    
    @property
    def borrowCells(self) -> List['BorrowCell']:
        return self.borrow_cells
    
    @borrowCells.setter
    def borrowCells(self, value: List['BorrowCell']):
        self.borrow_cells = value
    
    def addStar(self, star: Star):
        """添加星曜到宫位"""
        if isinstance(star, MajorStar):
            self.major_stars.append(star)
        elif isinstance(star, MinorStar):
            self.minor_stars.append(star)
        elif isinstance(star, MiniStar):
            self.mini_stars.append(star)
    
    def getNextICell(self, i: int) -> Optional['Cell']:
        """获取后第i个宫位"""
        cell = self
        for _ in range(i):
            if cell.next_cell:
                cell = cell.next_cell
            else:
                return None
        return cell
    
    def getPrevICell(self, i: int) -> Optional['Cell']:
        """获取前第i个宫位"""
        cell = self
        for _ in range(i):
            if cell.prev_cell:
                cell = cell.prev_cell
            else:
                return None
        return cell
    
    def __str__(self) -> str:
        """字符串表示"""
        temple_names = [temple.displayName for temple in self.temples]
        major_star_names = [star.displayName for star in self.major_stars]
        minor_star_names = [star.displayName for star in self.minor_stars]
        mini_star_names = [star.displayName for star in self.mini_stars]
        
        return f"Cell({self.sky.displayName}{self.ground.displayName}, 宫垣: {temple_names}, 主星: {major_star_names}, 小星: {minor_star_names}, 微型星: {mini_star_names})"
