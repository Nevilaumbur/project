import sqlite3
import hashlib

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

conn = sqlite3.connect('database.db')
c = conn.cursor()

#Buat tabel
c.execute('''
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL UNIQUE,
    password TEXT NOT NULL,
    role TEXT NOT NULL
)
''')

#Masukan username, password dan role
users = [
    ("admin", hash_password("admin123"), "admin"),
    ("operator", hash_password("operator123"), "operator"),
]
for u in users:
    try:
        c.execute("INSERT INTO users (username, password, role) VALUES (?, ?, ?)", u)
    except sqlite3.IntegrityError:
        print(f"Username {u[0]} sudah ada")
        
conn.commit()

c = conn.cursor()
c.execute("SELECT id, username, role FROM users")
print("Users di database:")
for row in c.fetchall():
    print(row)

conn.close()
print("Database dan user awal berhasil dibuat.")
