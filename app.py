from flask import Flask,render_template,request,redirect,url_for

import mysql.connector
app=Flask(__name__)

db=mysql.connector.connect(
    host="localhost",
    user="root",
    password="rohith1819",
    database="data"
)

cursor=db.cursor()
@app.route("/")
def register():
    return render_template("index.html")

@app.route("/add",methods=["post"])
def show():
    username=request.form["username"]
    password=request.form["password"]
    confirm=request.form["confirm_password"]
    if password==confirm:
        cursor.execute("insert into users(name,password) values(%s,%s)",(username,confirm)) 
        db.commit()
        return "successfully login"
    else:
        return "password incorrect try again"
@app.route("/login")
def login():
    return render_template("login.html")    

@app.route("/check",methods=["post"])
def check():
    user=request.form["user"]
    pa=request.form["pass"]

    cursor.execute("select * from users")
    all=cursor.fetchall()

    for i in all:
        if i[0] in user and i[1] in pa:
            return f"{user} welcome back to our website"
        
    return "invalid credentials"
if __name__=="__main__":
    app.run(debug=True)
