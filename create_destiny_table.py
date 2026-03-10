import sqlite3

# 创建数据库连接
conn = sqlite3.connect('app_system.sqlite3')
cursor = conn.cursor()

# 创建pal_destiny表
sql = '''
CREATE TABLE IF NOT EXISTS pal_destiny (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    year INTEGER NOT NULL,
    month INTEGER NOT NULL,
    day INTEGER NOT NULL,
    isLeapMonth INTEGER DEFAULT 0,
    bornTimeGround TEXT,
    configType TEXT NOT NULL,
    gender TEXT NOT NULL,
    lunar TEXT NOT NULL,
    create_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    update_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
'''

cursor.execute(sql)
conn.commit()
conn.close()

print("Created pal_destiny table successfully!")
