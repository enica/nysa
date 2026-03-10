from app.core.crud import CRUDBase
from app.models.system.pal_destiny import PalDestiny
from app.schemas.destiny import DestinyCreate, DestinyUpdate


class DestinyController(CRUDBase[PalDestiny, DestinyCreate, DestinyUpdate]):
    """命运控制器"""
    def __init__(self):
        super().__init__(model=PalDestiny)

    async def get_by_name(self, name: str) -> PalDestiny | None:
        """根据名字获取命运记录"""
        return await self.model.filter(name=name).first()


# 创建控制器实例
destiny_controller = DestinyController()
