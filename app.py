from flask import Flask, request, jsonify
from flask_cors import CORS
from routes.auth_routes import auth
from database.db import conn
import joblib
import os
import numpy as np

app = Flask(__name__)
CORS(app)

# ---------------- REGISTER BLUEPRINT ----------------
app.register_blueprint(auth)

# ---------------- LOAD ML MODEL ----------------
model = joblib.load("ml/model.pkl")

# ---------------- HOME ----------------
@app.route("/")
def home():
    return "UPI Fraud Detection Backend Running"

# ---------------- ADD TRANSACTION ----------------
@app.route("/add", methods=["POST"])
def add_transaction():

    data = request.json

    user_id = data["user_id"]
    upi_id = data["upi_id"]
    amount = data["amount"]
    merchant = data["merchant"]

    cursor = conn.cursor()

    sql = """
    INSERT INTO transactions(user_id, upi_id, amount, merchant, status)
    VALUES (%s, %s, %s, %s, %s)
    """

    cursor.execute(sql, (
        user_id,
        upi_id,
        amount,
        merchant,
        "PENDING"
    ))

    conn.commit()

    return jsonify({
        "message": "Transaction added successfully"
    })

# ---------------- PREDICT ----------------
@app.route("/predict", methods=["POST"])
def predict():

    transaction_id = request.json["transaction_id"]
    data = request.json["features"]

    features = np.array(data).reshape(1, -1)

    try:
        prediction = model.predict(features)

        result = "FRAUD" if prediction[0] == 1 else "NORMAL"

        cursor = conn.cursor()

        sql = "UPDATE transactions SET status=%s WHERE id=%s"

        cursor.execute(sql, (result, transaction_id))

        conn.commit()

        return jsonify({
            "prediction": result
        })

    except Exception as e:
        return jsonify({
            "error": str(e)
        })

# ---------------- GET TRANSACTIONS ----------------
@app.route("/transactions", methods=["GET"])
def get_transactions():

    cursor = conn.cursor()

    cursor.execute("SELECT * FROM transactions")

    rows = cursor.fetchall()

    result = []

    for row in rows:
        result.append({
            "id": row[0],
            "user_id": row[1],
            "upi_id": row[2],
            "amount": row[3],
            "merchant": row[4],
            "status": row[5]
        })

    return jsonify(result)

# ---------------- NEW: STATS API ----------------
@app.route("/stats", methods=["GET"])
def stats():

    cursor = conn.cursor()

    try:
        # total transactions
        cursor.execute("SELECT COUNT(*) FROM transactions")
        total = cursor.fetchone()[0]

        # fraud transactions (support both FRAUD or fraud)
        cursor.execute("SELECT COUNT(*) FROM transactions WHERE LOWER(status)='fraud'")
        fraud = cursor.fetchone()[0]

        # normal transactions
        cursor.execute("SELECT COUNT(*) FROM transactions WHERE LOWER(status)='normal'")
        normal = cursor.fetchone()[0]

        # percentage
        fraud_rate = (fraud / total) * 100 if total > 0 else 0

        return jsonify({
            "total": total,
            "fraud": fraud,
            "normal": normal,
            "fraud_rate": round(fraud_rate, 2)
        })

    except Exception as e:
        return jsonify({
            "error": str(e)
        }), 500

    finally:
        cursor.close()

# ---------------- DASHBOARD (HTML UI) ----------------
@app.route("/dashboard", methods=["GET"])
def dashboard():

    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM transactions")
    total = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM transactions WHERE status='FRAUD'")
    fraud = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM transactions WHERE status='NORMAL'")
    normal = cursor.fetchone()[0]

    return f"""
    <html>
    <head>
        <title>UPI Fraud Dashboard</title>
        <style>
            body {{
                font-family: Arial;
                margin: 0;
                padding: 0;
                background: linear-gradient(135deg, #1e3c72, #2a5298);
                color: white;
                text-align: center;
            }}

            h1 {{
                margin-top: 30px;
                font-size: 40px;
            }}

            .container {{
                display: flex;
                justify-content: center;
                gap: 30px;
                margin-top: 50px;
                flex-wrap: wrap;
            }}

            .card {{
                background: white;
                color: black;
                width: 220px;
                padding: 25px;
                border-radius: 15px;
                box-shadow: 0 10px 20px rgba(0,0,0,0.3);
                transition: 0.3s;
            }}

            .card:hover {{
                transform: scale(1.08);
            }}

            .title {{
                font-size: 18px;
                margin-bottom: 10px;
            }}

            .value {{
                font-size: 32px;
                font-weight: bold;
            }}

            .total {{ color: #007bff; }}
            .fraud {{ color: red; }}
            .normal {{ color: green; }}

            .footer {{
                margin-top: 50px;
                font-size: 14px;
                opacity: 0.8;
            }}
        </style>
    </head>

    <body>

        <h1>💳 UPI FRAUD DETECTION DASHBOARD</h1>

        <div class="container">

            <div class="card">
                <div class="title">Total Transactions</div>
                <div class="value total">{total}</div>
            </div>

            <div class="card">
                <div class="title">Fraud Transactions</div>
                <div class="value fraud">{fraud}</div>
            </div>

            <div class="card">
                <div class="title">Normal Transactions</div>
                <div class="value normal">{normal}</div>
            </div>

        </div>

        <div class="footer">
            Built with Flask + MySQL + ML 🚀
        </div>

    </body>
    </html>
    """

# ---------------- RUN SERVER ----------------
if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)