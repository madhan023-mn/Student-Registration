import os
import mysql.connector
from dotenv import load_dotenv

load_dotenv()

try:
    conn = mysql.connector.connect(
        host=os.getenv("DB_HOST1"),
        user=os.getenv("DB_USERNAME1"),
        password=os.getenv("DB_PASSWORD1"),
        database=os.getenv("DATABASE_NAME1")
    )

    print("Connected Successfully!")

except Exception as e:
    print("Connection Failed:", e)

finally:
    if 'conn' in locals() and conn.is_connected():
        conn.close()