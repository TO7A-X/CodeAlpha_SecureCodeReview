import sqlite3

# connect to database
conn = sqlite3.connect("users.db")
cursor = conn.cursor()

# create table
cursor.execute("CREATE TABLE IF NOT EXISTS users (username TEXT, password TEXT)")

# insert test user
cursor.execute("INSERT INTO users VALUES ('admin', 'admin123')")
conn.commit()


def login():
    username = input("Enter username: ")
    password = input("Enter password: ")

    # VULNERABLE QUERY (SQL Injection)
    query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"

    cursor.execute(query)
    result = cursor.fetchone()

    if result:
        print("Login Successful!")
    else:
        print("Login Failed!")


login()