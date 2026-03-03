from flask import Flask, render_template, request, redirect, session, send_file, flash
import sqlite3, pandas as pd
from datetime import datetime

app = Flask(__name__)
app.secret_key = "placewise_secret"

def get_db():
    return sqlite3.connect("database.db")

# ---------- INIT DATABASE ----------
db = get_db()
c = db.cursor()

c.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT,
    email TEXT UNIQUE,
    password TEXT,
    role TEXT
)
""")

c.execute("""
CREATE TABLE IF NOT EXISTS companies (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    role TEXT,
    location TEXT,
    vacancies INTEGER,
    package REAL,
    eligibility REAL,
    visit_date TEXT,
    placed INTEGER
)
""")
db.commit()
db.close()

# ---------- AUTH ----------
@app.route("/", methods=["GET","POST"])
def login():
    if request.method == "POST":
        db = get_db()
        user = db.execute(
            "SELECT username, role FROM users WHERE email=? AND password=?",
            (request.form["email"], request.form["password"])
        ).fetchone()

        if user:
            session["user"] = user[0]
            session["role"] = user[1]
            return redirect("/dashboard")
        else:
            flash("Invalid credentials")

    return render_template("login.html")

@app.route("/signup", methods=["GET","POST"])
def signup():
    if request.method == "POST":
        try:
            db = get_db()
            db.execute("""
                INSERT INTO users (username,email,password,role)
                VALUES (?,?,?,?)
            """, (
                request.form["username"],
                request.form["email"],
                request.form["password"],
                request.form["role"]
            ))
            db.commit()
            flash("Account created successfully!")
            return redirect("/")
        except:
            flash("Email already exists")

    return render_template("signup.html")

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")

# ---------- DASHBOARD ----------
@app.route("/dashboard")
def dashboard():
    if "user" not in session:
        return redirect("/")

    db = get_db()
    companies = db.execute("SELECT * FROM companies").fetchall()

    stats = {
        "total_companies": len(companies),
        "total_vacancies": sum(c[4] for c in companies),
        "total_placed": sum(c[8] for c in companies)
    }

    return render_template(
        "dashboard.html",
        companies=companies,
        stats=stats,
        role=session["role"]
    )

# ---------- ADD COMPANY (ADMIN) ----------
@app.route("/add", methods=["GET","POST"])
def add_company():
    if session.get("role") != "admin":
        return redirect("/dashboard")

    if request.method == "POST":
        db = get_db()
        db.execute("""
            INSERT INTO companies
            (name,role,location,vacancies,package,eligibility,visit_date,placed)
            VALUES (?,?,?,?,?,?,?,?)
        """, (
            request.form["name"],
            request.form["role"],
            request.form["location"],
            request.form["vacancies"],
            request.form["package"],
            request.form["eligibility"],
            request.form["visit_date"],
            request.form["placed"]
        ))
        db.commit()
        return redirect("/dashboard")

    return render_template("add_company.html")

# ---------- EXPORT EXCEL ----------
@app.route("/export")
def export():
    db = get_db()
    df = pd.read_sql("SELECT * FROM companies", db)
    path = "exports/placement_data.xlsx"
    df.to_excel(path, index=False)
    return send_file(path, as_attachment=True)

@app.route("/delete/<int:company_id>")
def delete_company(company_id):
    if session.get("role") != "admin":
        return redirect("/dashboard")

    db = get_db()
    db.execute("DELETE FROM companies WHERE id = ?", (company_id,))
    db.commit()

    return redirect("/dashboard")


if __name__ == "__main__":
    app.run(debug=True)
