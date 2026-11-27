import sqlite3 as sq
from flask import *

app=Flask(__name__)

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/regi")
def regi():
    return render_template("reg.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/login")
def login():
    return render_template("login.html")

@app.route("/gallary")
def gallary():
    return render_template("gallary.html")

@app.route("/formsave",methods=["GET","POST"])
def formsave():
    if request.method=="POST":
        fn = request.form["name"]
        em = request.form["email"]
        ps = request.form["password"]
        cn = request.form["contact"]
        gn = request.form["gender"]
        cr = request.form["course"]
        ad = request.form["address"]
        
        con = sq.connect("flask1.db")
        cur=con.cursor()
        cur.execute("insert into student(name, email, password, contact, gender, course, address) values(?,?,?,?,?,?,?)",[fn,em,ps,cn,gn,cr,ad])
        
        con.commit()
        con.close()
        return redirect(url_for("viewdata"))
    else:
        return "Something went wrong" 
    

@app.route('/viewdata')
def viewdata():

    con = sq.connect("flask1.db")
    cur = con.cursor()

    cur.execute("SELECT * FROM student")
    data = cur.fetchall()

    con.close()

    return render_template('viewdata.html', data=data)

@app.route("/delete/<int:id>")
def delete(id):
    con=sq.connect("flask1.db")
    cur=con.cursor()
    cur.execute("delete from student where id=?",[id])
    
    con.commit()
    
    return redirect(url_for("viewdata"))  

@app.route("/update/<int:id>")
def update(id):
    con=sq.connect("flask1.db")
    cur=con.cursor()
    cur.execute("select * from student where id=?",[id])
    data = cur.fetchone()
    
    con.close()
    
    return render_template("update.html",data=data)  
        
@app.route("/profilesave", methods =["GET","POST"])
def profilesave():
    
    if request.method=="POST":
        id = request.form["id"]
        fn = request.form["name"]
        em = request.form["email"]
        ps = request.form["password"]
        cn = request.form["contact"]
        gn = request.form["gender"]
        cr = request.form["course"]
        ad = request.form["address"]
        
        con=sq.connect("flask1.db")
        cur= con.cursor()
        cur.execute(""" update student set name=?, email=?, password=?, contact=?, gender=?, course=?, address=? where id=?""",[fn,em,ps,cn,gn,cr,ad,id])
        
        con.commit()
        con.close()
        
        return redirect(url_for("viewdata"))
    else:
        return "Something went wrong"
        
    

if __name__=="__main__":
    app.run(debug=True)