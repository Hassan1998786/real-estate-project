import sqlite3

conn = sqlite3.connect("real_estate.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS properties (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    area REAL NOT NULL,
    bedrooms INTEGER NOT NULL,
    bathrooms INTEGER NOT NULL,
    age INTEGER NOT NULL,
    city TEXT NOT NULL,
    price REAL NOT NULL
);
""")

cursor.execute("SELECT COUNT(*) FROM properties;")
count = cursor.fetchone()[0]

if count == 0:
    cursor.executemany("""
    INSERT INTO properties (area, bedrooms, bathrooms, age, city, price)
    VALUES (?, ?, ?, ?, ?, ?)
    """, [
        (120, 3, 2, 5, 'Jeddah', 850000),
        (150, 4, 3, 3, 'Jeddah', 1100000),
        (90, 2, 1, 10, 'Jeddah', 600000),
        (200, 5, 4, 2, 'Riyadh', 1800000),
        (180, 4, 3, 4, 'Riyadh', 1500000),
        (75, 2, 1, 12, 'Riyadh', 500000),
        (130, 3, 2, 6, 'Dammam', 700000),
        (160, 4, 3, 3, 'Dammam', 950000),
        (100, 2, 2, 8, 'Dammam', 650000),
        (220, 5, 4, 1, 'Jeddah', 2000000),
        (140, 3, 2, 7, 'Jeddah', 900000),
        (95, 2, 1, 9, 'Jeddah', 580000),
        (210, 5, 4, 2, 'Riyadh', 1750000),
        (170, 4, 3, 5, 'Riyadh', 1300000),
        (80, 2, 1, 11, 'Riyadh', 480000),
        (125, 3, 2, 6, 'Dammam', 720000),
        (155, 4, 3, 4, 'Dammam', 980000),
        (105, 2, 2, 9, 'Dammam', 620000),
        (240, 6, 5, 1, 'Jeddah', 2300000),
        (200, 5, 4, 3, 'Jeddah', 1700000),
    ])

conn.commit()
conn.close()
