from app.models.system.pal_destiny import PalDestiny

# 手动生成 SQLite 数据库脚本
def generate_sql():
    table_name = "pal_destiny"
    
    # 生成 CREATE TABLE 语句
    sql = f"CREATE TABLE IF NOT EXISTS {table_name} (\n"
    
    # 添加字段
    fields = []
    
    # id 字段
    fields.append("    id INTEGER PRIMARY KEY AUTOINCREMENT")
    
    # 其他字段
    fields.append("    name TEXT NOT NULL")
    fields.append("    year INTEGER NOT NULL")
    fields.append("    month INTEGER NOT NULL")
    fields.append("    day INTEGER NOT NULL")
    fields.append("    isLeapMonth INTEGER DEFAULT 0")
    fields.append("    bornTimeGround TEXT")
    fields.append("    configType TEXT NOT NULL")
    fields.append("    gender TEXT NOT NULL")
    fields.append("    lunar TEXT NOT NULL")
    fields.append("    create_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP")
    fields.append("    update_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP")
    
    # 拼接字段
    sql += ",\n".join(fields)
    
    # 结束语句
    sql += "\n);"
    
    print("Generated SQL for PalDestiny:")
    print(sql)

if __name__ == "__main__":
    generate_sql()
