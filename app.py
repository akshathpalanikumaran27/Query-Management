
from flask import Flask, jsonify, request, render_template
import sqlite3
import re

app = Flask(__name__)

def db_connection():
    conn = None
    try:
        conn = sqlite3.connect("car_sales.db")
    except sqlite3.error as e:
        print(e)
    return conn

@app.route('/', methods=['GET'])
def index():
    return render_template('index.html')

def get_total_records(cursor, query):

    count_query = re.sub(r'order by[\s\S]*', '', query, flags=re.IGNORECASE)
    count_query = re.sub(r'limit[\s\S]*', '', count_query, flags=re.IGNORECASE)
    
    final_count_query = f"SELECT COUNT(*) FROM ({count_query})"

    try:
        cursor.execute(final_count_query)
        total_records = cursor.fetchone()[0]
        return total_records
    except sqlite3.Error as e:
        print(f"Could not determine total records: {e}")
        return 0

@app.route('/query', methods=['POST'])
def query():
    conn = db_connection()
    cursor = conn.cursor()

    data = request.get_json()
    query_str = data.get('query')
    page = data.get('page', 1)
    limit = 30  # Records per page

    if not query_str.lower().strip().startswith('select'):
        return jsonify({'error': 'Only SELECT statements are allowed'}), 400

    total_records = get_total_records(cursor, query_str)

    query_for_pagination = re.sub(r'limit[\s\S]*', '', query_str, flags=re.IGNORECASE)
    query_for_pagination = query_for_pagination.strip().rstrip(';')

    offset = (page - 1) * limit
    paginated_query = f"{query_for_pagination} LIMIT {limit} OFFSET {offset}"

    try:
        cursor.execute(paginated_query)
        
        headers = [description[0] for description in cursor.description]
        page_data = [dict(zip(headers, row)) for row in cursor.fetchall()]
        
        return jsonify({
            'headers': headers,
            'data': page_data,
            'total_records': total_records,
            'page': page,
            'limit': limit
        })
    except sqlite3.Error as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    app.run(debug=True)
