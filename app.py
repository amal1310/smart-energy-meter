from flask import Flask, render_template, request, redirect, session, jsonify, flash
import sqlite3

app = Flask(__name__)
app.secret_key = "smart_meter_secret"

# ---------------- DATABASE SETUP ----------------
def init_db():
    conn = sqlite3.connect("users.db")
    conn.execute("""CREATE TABLE IF NOT EXISTS users(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username TEXT UNIQUE,
                    email TEXT,
                    password TEXT)""")
    conn.close()

init_db()

# ---------------- AUTH ROUTES ----------------
@app.route("/")
def home():
    if "user" in session:
        return render_template("index.html", username=session["user"])
    return redirect("/login")

@app.route("/register", methods=["GET","POST"])
def register():
    if request.method == "POST":
        u = request.form["username"]
        e = request.form["email"]
        p = request.form["password"]

        try:
            conn = sqlite3.connect("users.db")
            conn.execute("INSERT INTO users(username,email,password) VALUES(?,?,?)",(u,e,p))
            conn.commit()
            conn.close()
            flash("Registration successful! Please login.", "success")
            return redirect("/login")
        except:
            flash("Username already exists!", "error")
            return redirect("/register")

    return render_template("register.html")

@app.route("/login", methods=["GET","POST"])
def login():
    if request.method == "POST":
        u = request.form["username"]
        p = request.form["password"]

        conn = sqlite3.connect("users.db")
        user = conn.execute("SELECT * FROM users WHERE username=? AND password=?",(u,p)).fetchone()
        conn.close()

        if user:
            session["user"] = u
            return redirect("/")
        else:
            flash("Invalid username or password", "error")
            return redirect("/login")

    return render_template("login.html")

@app.route("/logout")
def logout():
    session.pop("user", None)
    flash("You have been logged out.", "success")
    return redirect("/login")

# ---------------- SMART METER API ----------------
@app.route("/data")
def data():
    return jsonify([])

@app.route("/relay", methods=["POST"])
def relay():
    return ("",200)

if __name__ == "__main__":
    app.run(debug=True)
