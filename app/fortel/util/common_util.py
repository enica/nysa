from typing import Dict, List, TypeVar, Generic

T = TypeVar('T')
U = TypeVar('U')


class CommonUtil:
    """通用工具类"""
    
    @staticmethod
    def mod(a: int, b: int) -> int:
        """取模运算，确保结果为正数"""
        return (a % b + b) % b
    
    class MapWrapper(Generic[T, U]):
        """Map包装器，用于链式调用"""
        
        def __init__(self, map_: Dict[T, U]):
            self.map = map_
        
        def put(self, key: T, value: U) -> 'MapWrapper[T, U]':
            """添加键值对"""
            self.map[key] = value
            return self
        
        def getMap(self) -> Dict[T, U]:
            """获取底层Map"""
            return self.map
