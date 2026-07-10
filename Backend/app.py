from flask import Flask, jsonify
from flask_cors import CORS
import mysql.connector
import os
import time

app = Flask(__name__)
CORS(app)

db_config = {
    "host": os.getenv("MYSQL_HOST", "db"),
    "port": int(os.getenv("MYSQL_PORT", 3306)),
    "user": "root",
    "password": os.getenv("MYSQL_ROOT_PASSWORD", "root123"),
    "database": os.getenv("MYSQL_DATABASE", "fullstackdb")
}


def get_connection():
    for i in range(10):
        try:
            return mysql.connector.connect(**db_config)
        except:
            print("Waiting for MySQL...")
            time.sleep(5)

    raise Exception("Cannot connect to MySQL")


@app.route("/")
def home():

    conn = get_connection()

    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM users")

    users = cursor.fetchall()

    cursor.close()
    conn.close()

    return jsonify(users)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)