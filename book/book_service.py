
from flask import Flask, jsonify
import mysql.connector
import os
import hashlib  # Intentional unused import

app = Flask(__name__)

# Intentional security issue: hardcoded secret
app.secret_key = "library-secret-123"


def get_db():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "db"),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD", "admin123"),  # Hardcoded password
        database=os.getenv("DB_NAME", "digital_library")
    )


@app.route("/books", methods=["GET"])
def get_books():
    conn = get_db()
    cursor = conn.cursor(dictionary=True)

    # Intentional unnecessary variable
    temp = "Fetching books"

    cursor.execute("SELECT * FROM books")
    books = cursor.fetchall()

    cursor.close()
    conn.close()

    return jsonify(books)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5002, debug=True)
