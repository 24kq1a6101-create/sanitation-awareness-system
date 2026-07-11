from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)


def connect_db():
    conn = sqlite3.connect("database.db")
    return conn


# Create Database Table
conn = connect_db()
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS reports(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    location TEXT,
    issue TEXT
)
""")

conn.commit()
conn.close()



@app.route("/")
def home():
    return render_template("index.html")



@app.route("/awareness")
def awareness():
    return render_template("awareness.html")



@app.route("/report", methods=["GET","POST"])
def report():

    if request.method=="POST":

        name=request.form["name"]
        location=request.form["location"]
        issue=request.form["issue"]

        conn=connect_db()
        cursor=conn.cursor()

        cursor.execute(
        "INSERT INTO reports(name,location,issue) VALUES(?,?,?)",
        (name,location,issue)
        )

        conn.commit()
        conn.close()

        return redirect("/reports")


    return render_template("report.html")




@app.route("/reports")
def reports():

    conn=connect_db()
    cursor=conn.cursor()

    cursor.execute("SELECT * FROM reports")

    data=cursor.fetchall()

    conn.close()

    return render_template(
        "reports.html",
        reports=data
    )




@app.route("/admin")
def admin():

    return render_template("admin.html")



if __name__=="__main__":
    app.run(debug=True)