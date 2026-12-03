import os
import psycopg2
from psycopg2.extras import RealDictCursor
from dotenv import load_dotenv
from flask import Flask,render_template

app = Flask(__name__)
ALLOWED_STATUSES = {"open", "in_progress", "closed"}

load_dotenv()
def get_conn():
    return psycopg2.connect(
        host=os.environ["DB_HOST"],
        dbname=os.environ["DB_NAME"],
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"],

)

@app.route("/health")
def health():
    try:
        run("SELECT 1")
        return {"status": "OK", "database": "reachable"}
    except Exception:
        return {"status": "FAIL", "database": "unreachable"}, 500

def run(sql, params=None):
    conn = get_conn()
    try:
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute(sql, params)

            results = cur.fetchall() if cur.description else None
        conn.commit()
        return results
    
    except Exception:
        conn.rollback()
        raise
   
    finally:
        conn.close()


@app.route("/")
def index():
    tickets = run("SELECT * FROM tickets")
    return render_template("index.html", tickets=tickets)