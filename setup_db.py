import sqlite3

# database create
conn = sqlite3.connect('scrap_bazar.db')
c = conn.cursor()

# users table
c.execute('''
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    mobile TEXT,
    address TEXT
)
''')

# items table
c.execute('''
CREATE TABLE IF NOT EXISTS items (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    rate REAL,
    image TEXT
)
''')

# sample items insert
items = [
    ("Iron", 180, "https://i.imgur.com/8y1PqJb.jpg"),
    ("Plastic", 70, "https://i.imgur.com/tj9aVZC.jpg"),
    ("PET", 120, "https://i.imgur.com/3yI3Q7H.jpg")
]

c.executemany("INSERT INTO items (name, rate, image) VALUES (?, ?, ?)", items)

conn.commit()
conn.close()

print("Database setup complete ✅")
# bookings table
c.execute("""
CREATE TABLE IF NOT EXISTS bookings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT,
    item TEXT,
    quantity TEXT,
    pickup_date TEXT,
    address TEXT
)
""")
