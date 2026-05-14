from flask import Blueprint, jsonify
from database.db import conn

dashboard = Blueprint("dashboard", __name__)

# ---------------- TOTAL ----------------
@dashboard.route("/total", methods=["GET"])
def total():

    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM transactions")
    total = cursor.fetchone()[0]

    return jsonify({"total_transactions": total})


# ---------------- FRAUD ----------------
@dashboard.route("/fraud", methods=["GET"])
def fraud():

    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM transactions WHERE status='FRAUD'")
    fraud = cursor.fetchone()[0]

    return jsonify({"fraud_count": fraud})


# ---------------- NORMAL ----------------
@dashboard.route("/normal", methods=["GET"])
def normal():

    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM transactions WHERE status='NORMAL'")
    normal = cursor.fetchone()[0]

    return jsonify({"normal_count": normal})


# ---------------- SUMMARY ----------------
@dashboard.route("/summary", methods=["GET"])
def summary():

    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM transactions")
    total = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM transactions WHERE status='FRAUD'")
    fraud = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM transactions WHERE status='NORMAL'")
    normal = cursor.fetchone()[0]

    return jsonify({
        "total_transactions": total,
        "fraud_count": fraud,
        "normal_count": normal
    })