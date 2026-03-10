from app.fortel.model.cell import Cell


class BorrowCell:
    """借星宫位类"""
    
    def __init__(self, weight: float, cell: Cell):
        self.weight = weight
        self.cell = cell
    
    @property
    def weight(self) -> float:
        return self._weight
    
    @weight.setter
    def weight(self, value: float):
        self._weight = value
    
    @property
    def cell(self) -> Cell:
        return self._cell
    
    @cell.setter
    def cell(self, value: Cell):
        self._cell = value
    
    def __str__(self) -> str:
        """字符串表示"""
        return f"BorrowCell(weight: {self.weight}, cell: {self.cell})"
