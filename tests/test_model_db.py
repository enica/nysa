import asyncio
from tortoise import Tortoise
from app.settings import APP_SETTINGS
from app.models.system.pal_destiny import PalDestiny

async def test_model_db():
    # 初始化Tortoise ORM
    print('Initializing Tortoise ORM...')
    await Tortoise.init(config=APP_SETTINGS.TORTOISE_ORM)
    
    try:
        # 手动设置默认连接
        PalDestiny._meta.default_connection = "conn_system"
        
        # 尝试创建一个命运记录
        print('Creating destiny record...')
        new_destiny = await PalDestiny.create(
            name="测试",
            year=2024,
            month=3,
            day=6,
            isLeapMonth=0,
            bornTimeGround="子",
            configType="SKY",
            gender="男",
            lunar="1"
        )
        print(f'Created destiny with id: {new_destiny.id}')
        
        # 尝试获取命运记录
        print('Getting destiny record...')
        destiny = await PalDestiny.get(id=new_destiny.id)
        print(f'Got destiny: {destiny.name}')
        
        # 尝试更新命运记录
        print('Updating destiny record...')
        destiny.name = "测试更新"
        await destiny.save()
        print(f'Updated destiny: {destiny.name}')
        
        # 尝试删除命运记录
        print('Deleting destiny record...')
        await destiny.delete()
        print('Deleted destiny')
        
        # 尝试获取命运列表
        print('Getting destiny list...')
        total = await PalDestiny.all().count()
        print(f'Total destinies: {total}')
        
    except Exception as e:
        print(f'Error: {str(e)}')
        import traceback
        print(f'Traceback: {traceback.format_exc()}')
    finally:
        # 关闭Tortoise ORM
        await Tortoise.close_connections()

if __name__ == '__main__':
    asyncio.run(test_model_db())
