import asyncio
from tortoise import Tortoise
from app.settings import APP_SETTINGS
from app.models.system.pal_destiny import PalDestiny

async def test_model_connection():
    # 初始化Tortoise ORM
    await Tortoise.init(config=APP_SETTINGS.TORTOISE_ORM)
    
    try:
        # 检查PalDestiny模型的配置
        print('PalDestiny model:')
        print(f'  _meta attributes: {dir(PalDestiny._meta)}')
        print(f'  Model: {PalDestiny}')
        print(f'  App label: {getattr(PalDestiny._meta, "app_label", "Not found")}')
        print(f'  DB: {getattr(PalDestiny._meta, "db", "Not found")}')
        
        # 尝试执行一个简单的查询
        print('\nTrying to execute a query...')
        total = await PalDestiny.all().count()
        print(f'Total records: {total}')
        print('Query successful!')
    except Exception as e:
        print(f'Error: {str(e)}')
    finally:
        # 关闭Tortoise ORM
        await Tortoise.close_connections()

if __name__ == '__main__':
    asyncio.run(test_model_connection())
