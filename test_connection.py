from db import get_connection

try:
    conn = get_connection()
    if conn.is_connected():
        print("✅ Successfully connected to MySQL database!")
    conn.close()
except Exception as e:
    print("❌ Error:", e)
