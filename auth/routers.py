from flask import Blueprint, render_template, request, redirect, url_for, session
import sqlite3
import os

auth_bp = Blueprint("auth", __name__, template_folder="templates")

DB_PATH = os.path.join("database", "user.db")


def get_db():
    return sqlite3.connect(DB_PATH)


# ---------------- LOGIN ----------------
@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email")
        password = request.form.get("password")

        conn = get_db()
        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM users WHERE email=? AND password=?",
            (email, password)
        )

        user = cursor.fetchone()
        conn.close()

        if user:
            session["user_id"] = user[0]
            session["email"] = user[1]
            return redirect(url_for("dashboard.dashboard"))

        return render_template("login.html", error="Invalid credentials")

    return render_template("login.html")


# ---------------- REGISTER ----------------
@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        email = request.form.get("email")
        password = request.form.get("password")

        conn = get_db()
        cursor = conn.cursor()

        try:
            cursor.execute(
                "INSERT INTO users (email, password) VALUES (?, ?)",
                (email, password)
            )
            conn.commit()
        except:
            conn.close()
            return render_template("register.html", error="User already exists")

        conn.close()
        return redirect(url_for("auth.login"))

    return render_template("register.html")