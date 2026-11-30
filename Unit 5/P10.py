import sqlite3

conn = sqlite3.connect("F1.db")
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS Drivers (
    id INTEGER PRIMARY KEY,
    name TEXT,
    team TEXT,
    points INTEGER
)
""")

cur.execute("DELETE FROM Drivers")

data = [
    (1, 'Lando Norris', 'McLaren', 25),
    (2, 'Oscar Piastri', 'McLaren', 18),
    (3, 'Charles Leclerc', 'Ferrari', 15),
    (4, 'Lewis Hamilton', 'Ferrari', 12),
    (5, 'Carlos Sainz', 'Williams', 10)
]

cur.executemany("INSERT INTO Drivers VALUES (?, ?, ?, ?)", data)
conn.commit()

print("Using fetchone():")
cur.execute("SELECT * FROM Drivers")
print(cur.fetchone())

print("\nUsing fetchmany():")
cur.execute("SELECT * FROM Drivers")
print(cur.fetchmany(3))

print("\nUsing fetchall():")
cur.execute("SELECT * FROM Drivers")
print(cur.fetchall())

conn.close()