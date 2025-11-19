import sqlite3

def connect_db():
    """Connect to the SQLite database."""
    return sqlite3.connect("hotel.db")

def setup_database():
    """Optional: Can be used to ensure database exists before using the project."""
    conn = connect_db()
    cursor = conn.cursor()
    
    conn.commit()
    conn.close()
