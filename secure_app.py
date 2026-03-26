import sqlite3
import bcrypt

# connect to database
conn = sqlite3.connect("users.db")
cursor = conn.cursor()

# create table
cursor.execute("CREATE TABLE IF NOT EXISTS users (username TEXT, password TEXT)")

# function to hash password
def hash_password(password):
    return bcrypt.hashpw(password.encode(), bcrypt.gensalt())

# insert user securely (only first time)
def create_user():
    username = "admin"
    password = "admin123"

    hashed = hash_password(password)

    cursor.execute("DELETE FROM users")  # reset for demo
    cursor.execute("INSERT INTO users VALUES (?, ?)", (username, hashed))
    conn.commit()

create_user()


def login():
    username = input("Enter username: ")
    password = input("Enter password: ")

    # SAFE QUERY (no SQL injection)
    cursor.execute("SELECT password FROM users WHERE username = ?", (username,))
    result = cursor.fetchone()

    if result:
        stored_password = result[0]

        # check hashed password
        if bcrypt.checkpw(password.encode(), stored_password):
            print("Login Successful!")
        else:
            print("Invalid password!")
    else:
        print("User not found!")


login()