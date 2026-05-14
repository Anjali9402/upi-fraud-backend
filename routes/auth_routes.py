from flask import Blueprint, request, jsonify
from database.db import conn
from flask_bcrypt import Bcrypt
import jwt
import datetime

auth = Blueprint("auth", __name__)

bcrypt = Bcrypt()

SECRET_KEY = "upi_secret_key"

# ---------------- REGISTER ----------------
@auth.route("/register", methods=["POST"])
def register():

    data = request.json

    username = data["username"]
    email = data["email"]
    password = data["password"]

    hashed_password = bcrypt.generate_password_hash(password).decode("utf-8")

    cursor = conn.cursor()

    sql = "INSERT INTO users(username, email, password) VALUES (%s,%s,%s)"

    cursor.execute(sql, (username, email, hashed_password))

    conn.commit()

    return jsonify({
        "message": "User registered successfully"
    })

# ---------------- LOGIN ----------------
@auth.route("/login", methods=["POST"])
def login():

    data = request.json

    email = data["email"]
    password = data["password"]

    cursor = conn.cursor()

    sql = "SELECT * FROM users WHERE email=%s"

    cursor.execute(sql, (email,))

    user = cursor.fetchone()

    if user:

        stored_password = user[3]

        if bcrypt.check_password_hash(stored_password, password):

            token = jwt.encode(
                {
                    "user_id": user[0],
                    "exp": datetime.datetime.utcnow() + datetime.timedelta(hours=1)
                },
                SECRET_KEY,
                algorithm="HS256"
            )

            return jsonify({
                "message": "Login successful",
                "token": token
            })

    return jsonify({
        "message": "Invalid email or password"
    })