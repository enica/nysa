import sqlite3

# 连接到SQLite数据库
conn = sqlite3.connect('app_system.sqlite3')
cursor = conn.cursor()

# 检查pal_destiny表是否存在
cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='pal_destiny';")
table_exists = cursor.fetchone()

if table_exists:
    print("pal_destiny表存在")
    # 查看表结构
    cursor.execute("PRAGMA table_info(pal_destiny);")
    columns = cursor.fetchall()
    print("表结构:")
    for column in columns:
        print(f"{column[1]}: {column[2]}")
else:
    print("pal_destiny表不存在")

# 关闭连接
conn.close()