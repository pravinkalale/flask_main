import sqlite3 as sq
con=sq.connect("flask1.db")
cur=con.cursor()

# cur.execute("create table student (id INTEGER PRIMARY KEY AUTOINCREMENT, name varchar(20), email varchar(20), password varchar(20), contact varchar(20), gender varchar(10), course varchar(50), address varchar(50))")

cur.execute("insert into student(name,email,password,contact,gender, course,address) values(?,?,?,?,?,?,?)",("pravin", "pk@gmail.com","1234","99603024","male","Python fullstack","nanded"))

con.commit()
con.close()