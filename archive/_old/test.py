import database 
import sqlite3 as sq
conn = sq.connect('TriDB.db')
cur = conn.cursor()

cur.execute('SELECT * FROM NODES')
data = cur.fetchone()
data2 = cur.fetchone()
data3 = cur.fetchall()
conn.close()
print(data2)
