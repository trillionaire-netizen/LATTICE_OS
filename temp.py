import sqlite3 as sq
conn = sq.connect('lattice.db')
cur = conn.cursor()

cur.execute("select * from questions")
all = cur.fetchall()
print(all)
conn.commit()
conn.close()