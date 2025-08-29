import psycopg2

conn = psycopg2.connect(
    dbname="tickets",
    user="postgres",
    password="Andryuxa17712",
    host="localhost",
    port="5432"
)
cur = conn.cursor()

cur.execute("CREATE TABLE IF NOT EXISTS users (id SERIAL PRIMARY KEY, name VARCHAR(50), email VARCHAR(100));")
cur.execute("CREATE TABLE IF NOT EXISTS events (id SERIAL PRIMARY KEY, title VARCHAR(100), price INT);")
cur.execute("CREATE TABLE IF NOT EXISTS tickets (id SERIAL PRIMARY KEY, user_id INT REFERENCES users(id), event_id INT REFERENCES events(id));")
conn.commit()

for u in [("Andriy", "andriy@email.com"), ("Olha", "olha@email.com"), ("Petro", "petro@email.com")]:
    cur.execute("INSERT INTO users (name, email) VALUES (%s, %s);", u)
for e in [("Концерт", 800), ("Вистава", 400), ("Фестиваль", 150)]:
    cur.execute("INSERT INTO events (title, price) VALUES (%s,%s);", e)
for t in [(1,1), (2,1), (3,1), (1,2), (2,2), (1,3), (2,3), (3,3)]:
    cur.execute("INSERT INTO tickets (user_id, event_id) VALUES (%s,%s);", t)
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

