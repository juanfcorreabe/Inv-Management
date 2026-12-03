import mysql.connector

mydb = mysql.connector.connect(
  host="localhost",
  user="root",
  password="MySQL",
  database="Hello_world"
)

mycursor = mydb.cursor()
run = True
while run:
  sql = "INSERT INTO hello_me (id, first_name, last_name, origin, age, alias, beard) VALUES (%s, %s, %s, %s, %s, %s, %s)"
  val = (6, "john", "roberts", "LA", 28, "him", True) 
  mycursor.execute(sql, val)

  mydb.commit()

  kp = int(input("Keep adding data? (1 for YES, other number for NO) "))
  if kp != 1:
    run = False
