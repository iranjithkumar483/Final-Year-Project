from flask import Flask, request, jsonify, render_template
from auth import auth_bp
from dashboard import dashboard_bp

import tensorflow as tf
import numpy as np
from PIL import Image
import os

# --------------------
# CREATE FLASK APP FIRST (IMPORTANT)
# --------------------
app = Flask(__name__)
app.secret_key = "supersecretkey"

# --------------------
# REGISTER BLUEPRINTS
# --------------------
app.register_blueprint(auth_bp)
app.register_blueprint(dashboard_bp)

# --------------------
# LOAD MODEL SAFELY
# --------------------
MODEL_PATH = "plant_disease_model.h5"
model = tf.keras.models.load_model(MODEL_PATH)

# --------------------
# HOME ROUTE
# --------------------
@app.route("/")
def home():
    return "AgroMind API Running"

# --------------------
# PREDICT DISEASE ROUTE
# --------------------
@app.route("/predict", methods=["POST"])
def predict():
    try:
        if "image" not in request.files:
            return jsonify({"error": "No image uploaded"})

        file = request.files["image"]

        img = Image.open(file).convert("RGB")
        img = img.resize((224, 224))
        img_array = np.array(img) / 255.0
        img_array = np.expand_dims(img_array, axis=0)

        prediction = model.predict(img_array)
        class_index = int(np.argmax(prediction))

        classes = [
            "Healthy",
            "Leaf Blight",
            "Powdery Mildew",
            "Rust"
        ]

        disease = classes[class_index]

        return jsonify({
            "disease": disease,
            "confidence": float(np.max(prediction))
        })

    except Exception as e:
        return jsonify({"error": str(e)})

# --------------------
# RUN APP
# --------------------
if __name__ == "__main__":
    app.run(debug=True)