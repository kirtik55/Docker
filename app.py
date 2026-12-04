from flask import Flask, render_template
import mysql.connector
import os

app = Flask(__name__)

@app.route('/')
def index():
    conn = None
    cursor = None

    try:
        conn = mysql.connector.connect(
            host=os.environ.get("DB_HOST", "db"),
            user=os.environ["DB_USER"],
            password=os.environ["DB_PASSWORD"],
            database=os.environ.get("DB_NAME", "testdb")
        )

        cursor = conn.cursor()
        cursor.execute(
            "SELECT id, name, email FROM users ORDER BY id"
        )
        users = cursor.fetchall()

        return render_template(
            "index.html",
            users=users,
            total_users=len(users)
        )

    except Exception:
        app.logger.exception("Database operation failed")
        return "Database operation failed", 503

    finally:
        if cursor is not None:
            cursor.close()
        if conn is not None:
            conn.close()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
