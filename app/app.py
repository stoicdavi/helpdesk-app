import os
import psycopg2
from psycopg2.extras import RealDictCursor
from dotenv import load_dotenv
from flask import Flask,render_template, request, redirect, url_for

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
    tickets = run(
        """   SELECT t.id, t.title, t.description, t.status, t.created_at, u.name
          FROM tickets t
          JOIN users u ON t.user_id = u.id
          ORDER BY t.created_at DESC""")
    users = run("SELECT id, name FROM users ORDER BY name")
    return render_template("index.html", tickets=tickets, users=users)


@app.route("/tickets", methods=["POST"])

def create_ticket():
    title = request.form.get("title", "").strip()
    description = request.form.get("description", "").strip()
    user_id = request.form.get("user_id")

    if not title or not description or not user_id:
        return {"error": "Missing required fields"}, 400

    run(
        "INSERT INTO tickets (title, description, user_id) VALUES (%s, %s, %s)",
        (title, description, user_id)
    )
    return redirect(url_for("index"))

@app.route("/tickets/<int:ticket_id>/status", methods=["POST"])
def update_status(ticket_id):
    status = request.form.get("status")
    if status not in ALLOWED_STATUSES:
        abort(400)

    run("UPDATE tickets SET status = %s WHERE id = %s", (status, ticket_id))
    return redirect(url_for("index"))


@app.route("/tickets/<int:ticket_id>/delete", methods=["POST"])
def delete_ticket(ticket_id):
    run("DELETE FROM tickets WHERE id = %s", (ticket_id,))
    return redirect(url_for("index"))