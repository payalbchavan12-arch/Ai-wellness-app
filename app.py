from flask import Flask, render_template, request, redirect, session
import sqlite3

app = Flask(__name__)
app.secret_key = "secret123"

def get_db():
    conn = sqlite3.connect("database.db")
    return conn


@app.route("/")
def home():
    return redirect("/login")


# Register
@app.route("/register", methods=["GET","POST"])
def register():

    if request.method == "POST":

        name = request.form["name"]
        email = request.form["email"]
        password = request.form["password"]

        conn = get_db()
        conn.execute("INSERT INTO users (name,email,password) VALUES (?,?,?)",(name,email,password))
        conn.commit()

        return redirect("/login")

    return render_template("register.html")


# Login
@app.route("/login", methods=["GET","POST"])
def login():

    if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        conn = get_db()

        user = conn.execute(
        "SELECT * FROM users WHERE email=? AND password=?",
        (email,password)).fetchone()

        if user:
            session["user"] = user[1]
            return redirect("/dashboard")

    return render_template("login.html")


# Dashboard
@app.route("/dashboard")
def dashboard():

    if "user" in session:
        return render_template("dashboard.html", name=session["user"])

    return redirect("/login")


# Mood Tracker
@app.route("/mood", methods=["GET","POST"])
def mood():

    if request.method == "POST":

        mood = request.form["mood"]

        conn = get_db()
        conn.execute("INSERT INTO mood (user,mood) VALUES (?,?)",(session["user"],mood))
        conn.commit()

        return redirect("/dashboard")

    return render_template("mood.html")

@app.route("/habits", methods=["GET","POST"])
def habits():

    if request.method == "POST":

        habit = request.form["habit"]

        conn = get_db()
        conn.execute("INSERT INTO habits (user,habit) VALUES (?,?)",(session["user"],habit))
        conn.commit()

        return redirect("/dashboard")

    return render_template("habits.html")
@app.route("/chat", methods=["GET","POST"])
def chat():

    response = ""

    if request.method == "POST":

        user_message = request.form["message"]

        # Simple AI responses
        if "stress" in user_message.lower():
            response = "Try deep breathing or a short walk."

        elif "sad" in user_message.lower():
            response = "Talking to a friend or listening to music may help."

        elif "tired" in user_message.lower():
            response = "Make sure you drink water and rest properly."

        else:
            response = "Take care of yourself and stay positive!"

    return render_template("chat.html", reply=response)
@app.route("/meditation")
def meditation():
    return render_template("meditation.html")

@app.route("/analytics")
def analytics():

    conn = get_db()

    data = conn.execute("""
    SELECT mood, COUNT(*) FROM mood
    GROUP BY mood
    """).fetchall()

    moods = []
    counts = []

    for row in data:
        moods.append(row[0])
        counts.append(row[1])

    return render_template("analytics.html", moods=moods, counts=counts)
if __name__ == "__main__":
    app.run(debug=True)