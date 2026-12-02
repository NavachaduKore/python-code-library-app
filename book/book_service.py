
from flask import Flask, jsonify, request
import mysql.connector
import os

app = Flask(__name__)

def get_db():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "db"),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD", "root"),
        database=os.getenv("DB_NAME", "digital_library")
    )


@app.route("/books", methods=["GET"])
def get_books():
    conn = get_db()
    cursor = conn.cursor(dictionary=True)

    # INTENTIONAL SQL INJECTION VULNERABILITY
    book_id = request.args.get("id")

    query = "SELECT * FROM books WHERE id = " + book_id

    cursor.execute(query)
    books = cursor.fetchall()

    cursor.close()
    conn.close()

    return jsonify(books)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5002, debug=True)
