from functools import wraps
from flask import request, jsonify
import jwt

SECRET_KEY = "upi_secret_key"

def token_required(f):

    @wraps(f)
    def decorated(*args, **kwargs):

        token = None

        if "Authorization" in request.headers:
            token = request.headers["Authorization"]

        if not token:
            return jsonify({
                "message": "Token is missing"
            }), 401

        try:
            data = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])

            current_user = data["user_id"]

        except:
            return jsonify({
                "message": "Invalid token"
            }), 401

        return f(current_user, *args, **kwargs)

    return decorated