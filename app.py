import sqlite3 as sq
from flask import *
import os

app=Flask(__name__)

DATABASE = os.path.join(app.root_path, "flask1.db")

def init_db():
    con = sq.connect(DATABASE)
    cur = con.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS student (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            email TEXT,
            password TEXT,
            contact TEXT,
            gender TEXT,
            course TEXT,
            address TEXT
        )
    """)

    con.commit()
    con.close()

init_db()

app.secret_key="india@11"

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/regi")
def regi():
    return render_template("reg.html")

@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/gallary")
def gallary():
    return render_template("gallary.html")

@app.route("/formsave",methods=["GET","POST"])
def formsave():
    if request.method=="POST":
        fn = request.form["name"]
        em = request.form["email"].strip().lower()
        ps = request.form["password"]
        cn = request.form["contact"]
        gn = request.form["gender"]
        cr = request.form["course"]
        ad = request.form["address"]
        
        con = sq.connect(DATABASE)
        cur=con.cursor()
        
        # Check existing email 
        cur.execute(
            "SELECT * FROM student WHERE LOWER(email) = ?",
            (em,)
        )
        
        data = cur.fetchone()
        
        if data:
            con.close()
            flash("This email is already registered!", "danger")
            return redirect(url_for("regi"))
        
        cur.execute("insert into student(name, email, password, contact, gender, course, address) values(?,?,?,?,?,?,?)",[fn,em,ps,cn,gn,cr,ad])
        
        con.commit()
        con.close()
        
        flash("Registration successfull", "success")
        return redirect(url_for("viewdata"))
    else:
        return "Something went wrong" 
    

@app.route('/viewdata')
def viewdata():
    
    #Check admin session 
    if session.get("admin") !=True:
        return redirect(url_for("admin_login"))

    con = sq.connect(DATABASE)
    cur = con.cursor()

    cur.execute("SELECT * FROM student")
    data = cur.fetchall()

    con.close()

    return render_template('viewdata.html', data=data)

@app.route("/delete/<int:id>")
def delete(id):
    if session.get("admin") != True:
        return redirect(url_for("admin_login"))
    
    con=sq.connect(DATABASE)
    cur=con.cursor()
    cur.execute("delete from student where id=?",[id])
    
    con.commit()
    con.close()
    
    flash("Student deleted successfully!", "success")
    
    return redirect(url_for("viewdata"))  

@app.route("/update/<int:id>")
def update(id):
    #check admin session 
    if session.get("admin") != True:
        return redirect(url_for("admin_login"))
    
    con=sq.connect(DATABASE)
    cur=con.cursor()
    cur.execute("select * from student where id=?",[id])
    data = cur.fetchone()
    
    con.close()
    
    if data is None:
        flash("Student not found!", "danger")
        return redirect(url_for("viewdata"))
     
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
        
        con=sq.connect(DATABASE)
        cur= con.cursor()
        cur.execute(""" update student set name=?, email=?, password=?, contact=?, gender=?, course=?, address=? where id=?""",[fn,em,ps,cn,gn,cr,ad,id])
        
        con.commit()
        con.close()
        
        return redirect(url_for("viewdata"))
    else:
        return "Something went wrong"
        
@app.route("/login")
def login():
    return render_template("login.html")

@app.route("/logincheck", methods = ["GET","POST"])
def logincheck():
    if request.method=="POST":
        un = request.form["email"]
        ps = request.form["password"]
        
        con = sq.connect(DATABASE)
        cur = con.cursor()
        cur.execute("select * from student where email = ? and password = ?",[un,ps])
        data=cur.fetchall()
        
        if data:
            session["username"]=un     #session start
            
            flash("Login Successfully!", "success")
            return redirect(url_for("dashboard"))
            # return "<script> window.alert('login Successfully');window.location.href='/dashboard';</script>"
        else:
            # return redirect(url_for("login"))
            return "<script> window.alert('login Failed');window.location.href='/login';</script>"
    else:
        return "Something went wrong"  

@app.route("/dashboard")
def dashboard():
    if session.get("username") is None:
        return redirect(url_for("login"))
    
    un = session.get("username")
        
    con = sq.connect(DATABASE)
    cur=con.cursor()
    
    cur.execute("select * from student where email=?",[un])
    data = cur.fetchone()
    
    con.close()
    
    if data is None:
        session.pop("username",None)
        return redirect(url_for("login"))
        
    return render_template("dashboard.html",data=data)        

 
@app.route("/logout")   
def logout():
    session.pop('username',None)            #session end
    flash ("Logged out successfully!", "success")
    return redirect(url_for("login"))

@app.route("/admin")
def admin_login():
    return render_template("admin_login.html")

@app.route("/admincheck", methods=["GET","POST"])
def admincheck():
    if request.method == "POST":
        un = request.form["username"]
        ps = request.form["password"]
        
        if un == "admin" and ps == "admin123":
            session["admin"] = True
            
            return redirect(url_for("viewdata"))
        else:
            flash("Invalid Admin Username or Password!", "danger")
            return redirect(url_for("admin_login"))
    
    return redirect(url_for("admin_login"))

@app.route("/adminlogout")
def adminlogout():

    session.pop("admin", None)

    flash("Admin logged out successfully!", "success")

    return redirect(url_for("admin_login"))

if __name__=="__main__":
    app.run(debug=True)