from app.models.system.pal_destiny import PalDestiny

# 检查PalDestiny模型
print('PalDestiny model:')
print(f'  Model: {PalDestiny}')
print(f'  Module: {PalDestiny.__module__}')
print(f'  __dict__ keys: {[k for k in PalDestiny.__dict__ if not k.startswith("_")]}')

# 检查_meta属性
print('\n_meta attributes:')
print(f'  _meta: {PalDestiny._meta}')
print(f'  _meta dir: {[k for k in dir(PalDestiny._meta) if not k.startswith("_")]}')

# 尝试访问default_connection
print('\nTrying to access default_connection:')
try:
    print(f'  default_connection: {PalDestiny._meta.default_connection}')
except Exception as e:
    print(f'  Error: {str(e)}')

# 尝试访问db
print('\nTrying to access db:')
try:
    print(f'  db: {PalDestiny._meta.db}')
except Exception as e:
    print(f'  Error: {str(e)}')
