import pymysql

conn = pymysql.connect(
    host="localhost",
    user="root",
    password="root123",
    database="upi_fraud_db"
)