from flask import Flask,render_template,request
import sqlite3
import datetime
import os

app = Flask(__name__)

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "user.db")

@app.route("/",methods=["GET","POST"])
def index():
    return(render_template("index.html"))

@app.route("/main",methods=["GET","POST"])
def main():
    # Only the login form on index.html sends "q"; the "Main" buttons on other pages don't
    name = request.form.get("q")
    if name:
        t = datetime.datetime.now()
        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()
        c.execute("insert into user (name, timestamp) values (?, ?)", (name, t))
        conn.commit()
        c.close()
        conn.close()
    return(render_template("main.html", name=name))

@app.route("/userLog",methods=["GET","POST"])
def userLog():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("select * from user")
    r = c.fetchall()
    c.close()
    conn.close()
    return(render_template("userLog.html", r=r))

@app.route("/deleteLog",methods=["GET","POST"])
def deleteLog():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("delete from user")
    conn.commit()
    c.close()
    conn.close()
    return(render_template("deleteLog.html"))

@app.route("/transferMoney",methods=["GET","POST"])
def transferMoney():
    return(render_template("transferMoney.html"))

@app.route("/depositMoney",methods=["GET","POST"])
def despositMoney():
    return(render_template("depositMoney.html"))

@app.route("/storeMsg",methods=["GET","POST"])
def storeMsg():
    return(render_template("storeMsg.html"))

if __name__ == "__main__":
        app.run()