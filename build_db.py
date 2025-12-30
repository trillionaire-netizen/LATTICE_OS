#connecting thr sqllite
import sqlite3 as sq

conn = sq.connect('dsa.db')

#cursor
cursor = conn.cursor()
#BLUEPRINT
cursor.execute('''CREATE TABLE IF NOT EXISTS nodes(
                                 ID INTEGER PRIMARY KEY AUTOINCREMENT,
                                 DAY_ID TEXT,
                                 TOPIC TEXT,
                                 DESC TEXT,
                                 FILE_NAME TEXT
                                 )
                                 ''')
conn.commit()
conn.close()
print(f'Database created successfully')
