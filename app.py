import sqlite3

def get_user_data(user_input):
    conn = sqlite3.connect("data.db")
    cursor = conn.cursor()

    # 🚨 Issue 1: SQL Injection
    query = "SELECT * FROM customers WHERE name = '" + user_input + "'"
    cursor.execute(query)

    result = cursor.fetchall()

    # 🚨 Issue 2: No Error Handling
    conn.close()
    return result


# 🚨 Issue 3: Hardcoded Sensitive Data
api_key = "ABC123SECRET"

def delete_user(user_id):
    conn = sqlite3.connect("data.db")
    cursor = conn.cursor()

    # 🚨 Issue 4: Unsafe Query (IDOR-like / Injection risk)
    query = "DELETE FROM customers WHERE id = " + user_id
    cursor.execute(query)

    conn.commit()
    conn.close()

# Test
print(get_user_data("Ali"))
