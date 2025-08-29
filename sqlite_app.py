import sqlite3

conn = sqlite3.connect("tickets.db")
cur = conn.cursor()

cur.execute("CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, email TEXT);")
cur.execute("CREATE TABLE IF NOT EXISTS events (id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT, price INTEGER);")
cur.execute("CREATE TABLE IF NOT EXISTS tickets (id INTEGER PRIMARY KEY AUTOINCREMENT, user_id INTEGER, event_id INTEGER);")
conn.commit()

for u in [("Andriy", "andriy@email.com"), ("Olha", "olha@email.com"), ("Petro", "petro@email.com")]:
    cur.execute(f"INSERT INTO users (name, email) VALUES ('{u[0]}', '{u[1]}');")
for e in [("Концерт", 800), ("Вистава", 400), ("Фестиваль", 150)]:
    cur.execute(f"INSERT INTO events (title, price) VALUES ('{e[0]}', {e[1]});")
for t in [(1,1), (2,1), (3,1), (1,2), (2,2), (1,3), (2,3), (3,3)]:
    cur.execute(f"INSERT INTO tickets (user_id, event_id) VALUES ({t[0]}, {t[1]});")
conn.commit()

cur.execute("SELECT t.id, u.name, e.title, e.price FROM tickets t JOIN users u ON t.user_id = u.id JOIN events e ON t.event_id = e.id;")
for ticket in cur.fetchall():
    print(ticket)

cur.execute("SELECT e.title, COUNT(t.id) FROM events e JOIN tickets t ON e.id = t.event_id GROUP BY e.id HAVING COUNT(t.id) > 5;")
for event in cur.fetchall():
    print(event)

cur.execute("SELECT DISTINCT u.name, u.email FROM users u JOIN tickets t ON u.id = t.user_id JOIN events e ON t.event_id = e.id WHERE e.price > 500;")
for user in cur.fetchall():
    print(user)

conn.close()
