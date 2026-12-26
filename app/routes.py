from flask import Blueprint, request, jsonify, render_template
from .security import validate_input

main_bp = Blueprint("main", __name__)

@main_bp.route("/")
def home():
     return render_template("index.html")

@main_bp.route("/data", methods=["POST"])
@validate_input
def handle_data():
    user_data = request.get_json()
    return jsonify({"status": "success", "received": user_data}), 200

