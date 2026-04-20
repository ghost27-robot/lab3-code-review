import sqlite3

# Hardcoded credentials
DB_PASSWORD = "admin123"
DB_USER = "root"

def login(username, password):
    
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    
    query = "SELECT * FROM users WHERE username = '" + username + "' AND password = '" + password + "'"
    
    cursor.execute(query)
    result = cursor.fetchone()
    
    return result

def get_all_users():
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    cursor.execute("SELECT username, password FROM users")
    return cursor.fetchall()

user_input = input("Enter username: ")
pass_input = input("Enter password: ")
print(login(user_input, pass_input))
