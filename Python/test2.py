import sqlite3

conn = sqlite3.connect("d:\SQL_1.db")
cursor = conn.cursor()

cursor.execute("select * from Users")
rows = cursor.fetchall()

for row in rows:
    print(row)

conn.close()