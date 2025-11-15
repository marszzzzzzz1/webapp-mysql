import os
import pymysql
from flask import Flask

app = Flask(__name__)

DB_HOST = os.getenv("DB_HOST", "db")
DB_NAME = os.getenv("DB_NAME", "appdb")
DB_USER = os.getenv("DB_USER", "appuser")
DB_PASSWORD = os.getenv("DB_PASSWORD", "apppass")


def get_connection():
    return pymysql.connect(
        host=DB_HOST,
        user=DB_USER,
        password=DB_PASSWORD,
        database=DB_NAME,
        cursorclass=pymysql.cursors.DictCursor,
    )


@app.route("/")
def index():
    try:
        conn = get_connection()
        with conn:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    CREATE TABLE IF NOT EXISTS mensajes (
                        id INT AUTO_INCREMENT PRIMARY KEY,
                        texto VARCHAR(255) NOT NULL
                    )
                    """
                )

                cur.execute("SELECT texto FROM mensajes LIMIT 1")
                row = cur.fetchone()

                if not row:
                    cur.execute(
                        "INSERT INTO mensajes (texto) VALUES (%s)",
                        ("Hola mundo desde Flask + MySQL + Docker",),
                    )
                    conn.commit()
                    cur.execute("SELECT texto FROM mensajes LIMIT 1")
                    row = cur.fetchone()

        mensaje = row["texto"] if row else "Sin mensajes (pero DB OK)"
        return f"<h1>{mensaje}</h1><p>Conexión a MySQL OK</p>"

    except Exception as e:
        return f"<h1>Error conectando a MySQL</h1><pre>{e}</pre>", 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
