
import csv
import sqlite3

# Connect to SQLite database
connection = sqlite3.connect("users.db")
cursor = connection.cursor()

# Create users table
cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        email TEXT UNIQUE
    )
""")

# Read CSV file
with open("users.csv", "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    print("CSV columns:", reader.fieldnames)
    for row in reader:
        cursor.execute("""
            INSERT OR IGNORE INTO users (name, email)
            VALUES (?, ?)
        """, (row["name"], row["email"]))

# Save records
connection.commit()

# Display saved records
cursor.execute("SELECT * FROM users")
users = cursor.fetchall()

print("Users stored in SQLite:")
for user in users:
    print(user)

connection.close()
