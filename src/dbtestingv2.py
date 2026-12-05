import sqlite3

conn = sqlite3.connect("sqlitetesting.db")
cursor = conn.cursor()

tabla = "testing"

res = cursor.execute(f"PRAGMA table_info({tabla})")

rows = res.fetchall()


a = ['?' for row in rows]
res = ", ".join(a)

ingdat = []

datos = [row[2] for row in rows]
def tip_datos(datos, ingdat):
    for dat in datos:
        if dat == "INTEGER":
            ingdat.append(int(input("Ingrese un dato(integer): ")))
        elif dat == "TEXT":
            ingdat.append(input("Ingrese un dato(string): "))
        elif dat == "BOOL":
            ingdat.append(bool(input("Ingrese un dato(booleano): ")))
    
tip_datos(datos, ingdat)

cursor.execute(
    f"INSERT INTO {tabla}  VALUES({res})",
    (ingdat)
)


conn.commit()
res2 = cursor.execute(f"SELECT * FROM {tabla}")
rows2 = res2.fetchall()

for row in rows2:
    print(row)
conn.close()