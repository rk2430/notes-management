import sqlite3

def connect():
    return sqlite3.connect('notes.db')

def addUser(username, email, password):
    conn = connect()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO users (username, email, password) VALUES (?, ?, ?)",
        (username, email, password)
    )
    conn.commit()
    conn.close()
    return True

def checkUserStatus(value):
    conn = connect()
    cur = conn.cursor()
    cur.execute(
        "SELECT * FROM users WHERE email=? OR username=?",
        (value, value)
    )
    result = cur.fetchone()
    conn.close()
    return True if result else False

def getPasswordFromDB(username):
    conn = connect()
    cur = conn.cursor()
    cur.execute(
        "SELECT password FROM users WHERE username=? OR email=?",
        (username, username)
    )
    result = cur.fetchone()
    conn.close()
    return result[0]

def updatePassword(email, password):
    conn = connect()
    cur = conn.cursor()
    cur.execute(
        "UPDATE users SET password=? WHERE email=?",
        (password, email)
    )
    conn.commit()
    conn.close()
    return True
