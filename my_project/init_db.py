import sqlite3

connection = sqlite3.connect('database.db')

cursor = connection.cursor()


cursor.execute('''
    CREATE TABLE IF NOT EXISTS users (
        id TEXT PRIMARY KEY,
        pw TEXT NOT NULL,
        species TEXT,
        age INTEGER,
        weight TEXT,
        neighborhood TEXT
    )
''')

connection.commit()
connection.close()

print("성공적으로 데이터베이스와 테이블이 생성되었습니다! 🐾")