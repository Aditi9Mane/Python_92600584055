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

# Delete previous records
cur.execute("DELETE FROM Drivers")

# Insert records
cur.execute("INSERT INTO Drivers VALUES (1, 'Lando Norris', 'McLaren', 25)")
cur.execute("INSERT INTO Drivers VALUES (2, 'Oscar Piastri', 'McLaren', 18)")
cur.execute("INSERT INTO Drivers VALUES (3, 'Charles Leclerc', 'Ferrari', 15)")
cur.execute("INSERT INTO Drivers VALUES (4, 'Lewis Hamilton', 'Ferrari', 12)")

conn.commit()

# Display records
cur.execute("SELECT * FROM Drivers")

for row in cur.fetchall():
    print(row)

conn.close()