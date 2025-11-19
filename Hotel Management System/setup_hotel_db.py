import sqlite3

conn = sqlite3.connect("hotel.db")
cursor = conn.cursor()

# Users table
cursor.execute

# Rooms table
cursor.execute

# Bookings table
cursor.execute

# Add default admin user
cursor.execute("SELECT * FROM users WHERE username='admin'")
if not cursor.fetchone():
    cursor.execute("INSERT INTO users (username, password) VALUES (?, ?)", ("admin", "admin"))

# Add sample rooms if empty
cursor.execute("SELECT COUNT(*) FROM rooms")
if cursor.fetchone()[0] == 0:
    for room in range(101, 111):
        cursor.execute("INSERT INTO rooms (room_number, type, status) VALUES (?, ?, ?)", (room, "Standard", "Available"))

conn.commit()
conn.close()

print("Database setup complete!")
