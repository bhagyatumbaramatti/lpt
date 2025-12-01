from flask import Flask, render_template, request, redirect, url_for, jsonify
import sqlite3

app = Flask(__name__)

# ---------- CREATE TABLE ----------
def create_db():
    conn = sqlite3.connect("tracker.db")
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS progress(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            subject TEXT,
            goal_hours INTEGER,
            completed_hours INTEGER
        )
    """)
    conn.commit()
    conn.close()

create_db()

# ---------- HOME PAGE ----------
@app.route("/")
def index():
    return render_template("index.html")

# ---------- TRACKER PAGE ----------
@app.route("/tracker", methods=["GET", "POST"])
def tracker():
    conn = sqlite3.connect("tracker.db")
    c = conn.cursor()

    if request.method == "POST":
        subject = request.form["subject"]
        goal = request.form["goal_hours"]
        completed = request.form["completed_hours"]

        c.execute("INSERT INTO progress(subject, goal_hours, completed_hours) VALUES (?,?,?)",
                  (subject, goal, completed))
        conn.commit()

    c.execute("SELECT * FROM progress")
    data = c.fetchall()
    conn.close()

    return render_template("tracker.html", data=data)

# ---------- API FOR GRAPH ----------
@app.route("/progress_data")
def progress_data():
    conn = sqlite3.connect("tracker.db")
    c = conn.cursor()
    c.execute("SELECT subject, completed_hours, goal_hours FROM progress")
    rows = c.fetchall()
    conn.close()

    subjects = [r[0] for r in rows]
    completed = [r[1] for r in rows]
    goals = [r[2] for r in rows]

    return jsonify({"subjects": subjects, "completed": completed, "goals": goals})


if __name__ == "__main__":
    app.run(debug=True)