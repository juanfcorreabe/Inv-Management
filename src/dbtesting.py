import sqlite3

conn = sqlite3.connect("sqlitetesting.db")
cursor = conn.cursor()


cursor.execute(
    "INSERT INTO testing (id, name, alive) VALUES (?, ?, ?)",
    (30, "Soul", True)

)

cursor.execute("SELECT * FROM testing")

rows = cursor.fetchall()

for row in rows:
    print(row)
conn.commit()
conn.close()