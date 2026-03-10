import asyncio
from tortoise import Tortoise
from app.settings.config import settings
from app.models.system.pal_destiny import PalDestiny

async def check_table():
    await Tortoise.init(config=settings.TORTOISE_ORM)
    
    # 删除旧表
    conn = Tortoise.get_connection("conn_system")
    await conn.execute_query("DROP TABLE IF EXISTS pal_destiny")
    print(f"旧表 'pal_destiny' 已删除")
        
    # 创建新表
    await Tortoise.generate_schemas()
    print(f"新表 'pal_destiny' 已创建")
    
    await Tortoise.close_connections()

if __name__ == "__main__":
    asyncio.run(check_table())