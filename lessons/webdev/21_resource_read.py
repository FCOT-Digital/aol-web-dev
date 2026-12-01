from sqlite3 import connect, Row
from flask import Flask, request, jsonify
import os

app = Flask(__name__)
script_dir = os.path.dirname(os.path.abspath(__file__))
database = os.path.join(script_dir, "db", "21_read.db")

with connect(database) as connection:
    cursor = connection.cursor()
    cursor.execute(
        '''
        CREATE TABLE IF NOT EXISTS users (
            email TEXT PRIMARY KEY,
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
    return app.send_static_file('21_read.html')

@app.route('/api/users', methods=['GET'])
def list_users():
    with connect(database) as connection:
        connection.row_factory = Row
        cursor = connection.cursor()
        cursor.execute('SELECT * FROM users')
        users = cursor.fetchall()
        return [dict(user) for user in users]

@app.route('/api/users/<email>', methods=['GET'])
def get_user(email):
    with connect(database) as connection:
        connection.row_factory = Row
        cursor = connection.cursor()
        cursor.execute(
            'SELECT * FROM users WHERE email = ?',
            (email,)
        )
        user = cursor.fetchone()
        if user is None:
            return jsonify({'error': 'User not found'}), 404
        return dict(user)

if __name__ == '__main__':
    app.run()
