import os
import psycopg2
from psycopg2.extras import RealDictCursor
from dotenv import load_dotenv


load_dotenv()
def get_conn():
    return psycopg2.connect(
        host=os.environ["DB_HOST"],
        dbname=os.environ["DB_NAME"],
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"],

)

# test database connection
try:
    conn = get_conn()
    print("Database connection successful")
    conn.close()
except Exception as e:
    print(f"Database connection failed: {e}")
