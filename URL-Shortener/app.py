
from flask import Flask, request, jsonify, redirect, render_template
import sqlite3
import secrets
import string
from urllib.parse import urlparse

app = Flask(__name__)

# Connect to our database
def get_db_connection():
    conn = sqlite3.connect('urls.db')
    conn.row_factory = sqlite3.Row
    return conn

# Create our database table
def create_table():
    conn = get_db_connection()

    conn.execute('''
        CREATE TABLE IF NOT EXISTS urls (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            short_code TEXT UNIQUE NOT NULL,
            original_url TEXT NOT NULL
        )
    ''')

    conn.commit()
    conn.close()

# Generate a unique short code
def generate_short_code():
    characters = string.ascii_letters + string.digits

    while True:
        short_code = ''.join(
            secrets.choice(characters) for _ in range(6)
        )

        conn = get_db_connection()
        existing_url = conn.execute(
            'SELECT id FROM urls WHERE short_code = ?',
            (short_code,)
        ).fetchone()
        conn.close()

        if existing_url is None:
            return short_code

# Homepage
@app.route('/')
def home():
    return render_template('index.html')

# API endpoint to shorten URLs
@app.route('/shorten', methods=['POST'])
def shorten_url():
    data = request.get_json(silent=True)

    if not data or 'url' not in data:
        return jsonify({'error': 'URL is required'}), 400

    original_url = data['url'].strip()

    if not original_url:
        return jsonify({'error': 'Please enter a URL'}), 400

    parsed_url = urlparse(original_url)

    if parsed_url.scheme not in ('http', 'https') or not parsed_url.netloc:
        return jsonify({
            'error': 'Please enter a valid URL starting with http:// or https://'
        }), 400

    short_code = generate_short_code()

    conn = get_db_connection()
    conn.execute(
        'INSERT INTO urls (short_code, original_url) VALUES (?, ?)',
        (short_code, original_url)
    )
    conn.commit()
    conn.close()

    short_url = request.host_url + short_code

    return jsonify({
        'original_url': original_url,
        'short_url': short_url,
        'short_code': short_code
    }), 201

# Run our application

# Redirect to the original URL
@app.route('/<short_code>')
def redirect_url(short_code):
    conn = get_db_connection()

    url_data = conn.execute(
        'SELECT original_url FROM urls WHERE short_code = ?',
        (short_code,)
    ).fetchone()

    conn.close()

    if url_data is None:
        return jsonify({'error': 'Short URL not found'}), 404

    return redirect(url_data['original_url'])

if __name__ == '__main__':
    create_table()
    app.run(debug=True)
