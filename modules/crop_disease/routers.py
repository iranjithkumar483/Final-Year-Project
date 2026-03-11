from flask import Blueprint, render_template

crop_disease_bp = Blueprint(
    "crop_disease",
    __name__,
    template_folder="templates"
)

@crop_disease_bp.route("/crop-disease")
def crop_disease():
    return render_template("crop_disease.html")