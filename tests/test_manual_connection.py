import asyncio
from tortoise import Tortoise
from app.settings import APP_SETTINGS
from app.models.system.pal_destiny import PalDestiny

async def test_manual_connection():
    # 手动设置default_connection
    print('Manually setting default_connection...')
    PalDestiny._meta.default_connection = "conn_system"
    print(f'  default_connection: {PalDestiny._meta.default_connection}')
    
    # 初始化Tortoise ORM
    print('\nInitializing Tortoise ORM...')
    await Tortoise.init(config=APP_SETTINGS.TORTOISE_ORM)
    
    try:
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
    asyncio.run(test_manual_connection())
