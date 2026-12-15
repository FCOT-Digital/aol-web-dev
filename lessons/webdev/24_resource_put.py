from flask import Flask, request, jsonify
from pathlib import Path
import sqlite3

app = Flask(__name__)

def get_db_connection():
    db_path = Path(__file__).parent / "db" / "24_put.db"
    connection = sqlite3.connect(db_path)
    connection.row_factory = sqlite3.Row
    return connection

def init_db():
    with get_db_connection() as connection:
        cursor = connection.cursor()
        cursor.execute(
            '''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                email TEXT NOT NULL UNIQUE,
                display_name TEXT NOT NULL,
                role TEXT NOT NULL
            )
            '''
        )
        cursor.execute(
            '''
            INSERT OR IGNORE INTO users
            (email, display_name, role)
            VALUES (?, ?, ?)
            ''',
            ('user@example.com', 'John Doe', 'SysAdmin')
        )

@app.route('/')
def home_page():
    return app.send_static_file('24_put.html')

@app.route('/api/users', methods=['GET'])
def list_users():
    with get_db_connection() as connection:
        cursor = connection.cursor()
        cursor.execute('SELECT * FROM users')
        users = cursor.fetchall()
        return [dict(user) for user in users]

@app.route('/api/users/<id>', methods=['PUT'])
def update_user(id):
    data = request.get_json()
    display_name = data.get('display_name')
    role = data.get('role')
    email = data.get('email')

    if not display_name:
        return 'Missing display_name', 400
    if not role:
        return 'Missing role', 400
    if not email:
        return 'Missing email', 400

    with get_db_connection() as connection:
        cursor = connection.cursor()
        cursor.execute(
            '''
            UPDATE users
            SET display_name = ?, role = ?, email = ?
            WHERE id = ?
            ''',
            (display_name, role, email, id)
        )
        if cursor.rowcount == 0:
            return 'User not found', 404

    return 'User updated successfully', 200

if __name__ == '__main__':
    init_db()
    app.run()
