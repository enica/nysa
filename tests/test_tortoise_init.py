import asyncio
from tortoise import Tortoise, run_async
from app.settings import APP_SETTINGS

async def test_tortoise_init():
    # 初始化Tortoise ORM
    print('Initializing Tortoise ORM...')
    await Tortoise.init(config=APP_SETTINGS.TORTOISE_ORM)
    
    try:
        # 检查已注册的模型
        print('\nRegistered models:')
        for app_name, models in Tortoise.apps.items():
            print(f'App: {app_name}')
            for model_name, model in models.items():
                print(f'  Model: {model_name}')
                print(f'    Full name: {model.__name__}')
                print(f'    Table: {model._meta.db_table}')
                print(f'    Default connection: {model._meta.default_connection}')
                print(f'    DB: {model._meta.db}')
    except Exception as e:
        print(f'Error: {str(e)}')
    finally:
        # 关闭Tortoise ORM
        await Tortoise.close_connections()

if __name__ == '__main__':
    run_async(test_tortoise_init())
