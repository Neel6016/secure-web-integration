# app/security.py
from functools import wraps
from flask import request, jsonify

def validate_input(f):
    """
    Ensures that the request contains expected JSON data.
    Prevents malformed data from reaching the core logic.
    """
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not request.is_json:
            return jsonify({"error": "Invalid Content-Type, expected JSON"}), 400
        return f(*args, **kwargs)
    return decorated_function

def apply_security_headers(response):
    response.headers["Content-Security-Policy"] = "default-src 'self'"
    response.headers["Strict-Transport-Security"] = "max-age=31536000; includeSubDomains"
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    return response
