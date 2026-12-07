from flask import Flask,render_template,request
import pysqlite3
import datetime

app = Flask(__name__)

@app.route("/",methods=["GET","POST"])
def index():
    return(render_template("index.html"))

@app.route("/main",methods=["GET","POST"])
def main():
    name = request.form.get("q")
    t = datetime.datetime.now()
    conn = pysqlite3.connect('user.db')
    c = conn.cursor()
    c.execute("INSERT INTO user (name, timestamp) values (?,?)", (name,t))
    conn.commit()
    c.close()
    conn.close()
    return(render_template("main.html"))

@app.route("/transferMoney",methods=["GET","POST"])
def transferMoney():
    return(render_template("transferMoney.html"))

@app.route("/depositMoney",methods=["GET","POST"])
def despositMoney():
    return(render_template("depositMoney.html"))

@app.route("/storeMsg",methods=["GET","POST"])
def storeMsg():
    return(render_template("storeMsg.html"))

@app.route("/log",methods=["GET","POST"])
def log():
    conn = pysqlite3.connect('user.db')
    c = conn.cursor()
    c.execute("select * from user")
    r = ""
    for row in c:
        print (row)
        r = r + str (row)
    c.close()
    conn.close ()
    return(render_template("log.html",r=r))

@app.route("/deleteLog",methods=["GET","POST"])
def deleteLog():
    conn = pysqlite3.connect('user.db')
    c = conn.cursor()
    c.execute("DELETE FROM user")
    conn.commit()
    c.close()
    conn.close()
    return(render_template("deleteLog.html"))

@app.route("/vote",methods=["GET","POST"])
def vote():
    return(render_template("vote.html"))

if __name__ == "__main__":
        app.run()