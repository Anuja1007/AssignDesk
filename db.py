import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",       # ← 🔁 Replace this
        password="Anuja@1007",   # ← 🔁 Replace this
        database="assignment_system"
    )
    print("Connected to DB:", conn.database)  # ✅ Add this line
    return conn
