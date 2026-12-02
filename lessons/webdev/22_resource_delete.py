import sqlite3
from flask import Flask
import os

app = Flask(__name__)

def get_db_connection():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    database = os.path.join(script_dir, "db", "22.db")
    connection = sqlite3.connect(database)
    connection.row_factory = sqlite3.Row
    return connection

def init_db():
    with get_db_connection() as connection:
        cursor = connection.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                email TEXT PRIMARY KEY,
                display_name TEXT NOT NULL,
                role TEXT NOT NULL
            )
        ''')
        cursor.executemany(
            '''
                INSERT OR IGNORE INTO users
                (email, display_name, role)
                VALUES (?, ?, ?)
            ''',
            [
                ('a.inn@example.com', 'Adam Inn', 'SysAdmin'),
                ('b.smith@example.com', 'Bob Smith', 'User'),
                ('c.jones@example.com', 'Charlie Jones', 'User')
            ]
        )

@app.route('/')
def home_page():
    return app.send_static_file('22.html')

@app.route('/api/users', methods=['GET'])
def list_users():
    with get_db_connection() as connection:
        cursor = connection.cursor()
        cursor.execute('SELECT * FROM users')
        users = cursor.fetchall()
        return [dict(user) for user in users]

@app.route('/api/users/<email>', methods=['GET'])
def get_user(email):
    with get_db_connection() as connection:
        cursor = connection.cursor()
        cursor.execute(
            'SELECT * FROM users WHERE email = ?',
            (email,)
        )
        user = cursor.fetchone()
        if user is None:
            return 'User not found', 404
        return dict(user)

@app.route('/api/users/<email>', methods=['DELETE'])
def delete_user(email):
    with get_db_connection() as connection:
        cursor = connection.cursor()
        cursor.execute(
            'DELETE FROM users WHERE email = ?',
            (email,)
        )
        if cursor.rowcount == 0:
            return 'User not found', 404
        return '', 204

if __name__ == '__main__':
    init_db()
    app.run()
