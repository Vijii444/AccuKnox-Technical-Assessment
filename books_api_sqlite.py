
import requests
import sqlite3

# Step 1: Connect to the Books API
url = "https://openlibrary.org/search.json?q=python&limit=5"

try:
    response = requests.get(url, timeout=15)
    response.raise_for_status()

    # Convert API response into Python data
    data = response.json()
    books = data.get("docs", [])

    print("API connected successfully!")

    # Step 2: Connect to SQLite database
    connection = sqlite3.connect("books.db")
    cursor = connection.cursor()

    # Step 3: Create books table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT UNIQUE,
            author TEXT,
            year INTEGER
        )
    """)

    connection.commit()
    print("Database and table created successfully!")

    # Step 4: Insert book details into database
    for book in books:
        title = book.get("title", "Unknown")

        authors = book.get("author_name", ["Unknown"])
        author = authors[0] if authors else "Unknown"

        year = book.get("first_publish_year")

        cursor.execute("""
            INSERT OR IGNORE INTO books (title, author, year)
            VALUES (?, ?, ?)
        """, (title, author, year))

    connection.commit()
    print("Books inserted successfully!")

    # Step 5: Retrieve and display saved books
    cursor.execute("SELECT * FROM books")

    saved_books = cursor.fetchall()

    print("\nBooks stored in SQLite database:")
    for book in saved_books:
        print(book)

except requests.exceptions.RequestException as error:
    print("API request failed:", error)

except sqlite3.Error as error:
    print("Database error:", error)

finally:
    if "connection" in locals():
        connection.close()
        print("\nDatabase connection closed.")
