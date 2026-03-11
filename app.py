from flask import Flask

from auth.routers import auth_bp
from dashboard.routers import dashboard_bp
from modules.crop_disease import crop_disease_bp   # 👈 IMPORT FROM PACKAGE

app = Flask(__name__)
app.secret_key = "supersecretkey"

app.register_blueprint(auth_bp)
app.register_blueprint(dashboard_bp)
app.register_blueprint(crop_disease_bp)

if __name__ == "__main__":
    app.run(debug=True)