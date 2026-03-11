from flask import Blueprint, render_template, request, redirect, session, url_for
import sqlite3

auth_bp = Blueprint("auth", __name__)

DB_PATH = "user.db"


def get_db_connection():
    return sqlite3.connect(DB_PATH)


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    error = None

    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        conn = get_db_connection()
        cursor = conn.cursor()

        cursor.execute(
            "SELECT id, email FROM users WHERE email=? AND password=?",
            (email, password)
        )
        user = cursor.fetchone()
        conn.close()

        if user:
            # ✅ SET SESSION (THIS WAS MISSING / WRONG EARLIER)
            session["user_id"] = user[0]
            session["email"] = user[1]

            # ✅ REDIRECT TO DASHBOARD
            return redirect(url_for("dashboard.dashboard"))

        else:
            error = "Invalid email or password"

    return render_template("login.html", error=error)


@auth_bp.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("auth.login"))