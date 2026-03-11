from flask import Blueprint, render_template, session, redirect, url_for

# Create Blueprint
dashboard_bp = Blueprint("dashboard", __name__)

# =========================
# DASHBOARD HOME
# =========================
@dashboard_bp.route("/dashboard")
def dashboard():
    if "user_id" not in session:
        return redirect(url_for("auth.login"))
    return render_template("dashboard.html")


# =========================
# CROP DISEASE DETECTION
# =========================
@dashboard_bp.route("/crop-disease")
def crop_disease():
    if "user_id" not in session:
        return redirect(url_for("auth.login"))
    return render_template("crop_disease.html")


# =========================
# AI ASSISTANT
# =========================
@dashboard_bp.route("/ai-assistant")
def ai_assistant():
    if "user_id" not in session:
        return redirect(url_for("auth.login"))
    return render_template("ai_assistant.html")


# =========================
# WEATHER PREDICTION
# =========================
@dashboard_bp.route("/weather")
def weather():
    if "user_id" not in session:
        return redirect(url_for("auth.login"))
    return render_template("weather.html")


# =========================
# FERTILIZER RECOMMENDATION
# =========================
@dashboard_bp.route("/fertilizer")
def fertilizer():
    if "user_id" not in session:
        return redirect(url_for("auth.login"))
    return render_template("fertilizer.html")


# =========================
# CROP CALENDAR
# =========================
@dashboard_bp.route("/crop-calendar")
def crop_calendar():
    if "user_id" not in session:
        return redirect(url_for("auth.login"))
    return render_template("crop_calendar.html")


# =========================
# GOVERNMENT SCHEMES
# =========================
@dashboard_bp.route("/government-schemes")
def government_schemes():
    if "user_id" not in session:
        return redirect(url_for("auth.login"))
    return render_template("government_schemes.html")