from flask import Flask, render_template, request, redirect, url_for, session
import sqlite3
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'super_secret_key'
DB_NAME = "mall_data.db"

def get_db_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

# --- SIGNUP ROUTE (NEW) ---
@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        conn = get_db_connection()
        try:
            conn.execute('INSERT INTO users (username, password) VALUES (?, ?)', (username, password))
            conn.commit()
            conn.close()
            return redirect(url_for('login'))
        except sqlite3.IntegrityError:
            return render_template('signup.html', error="Username already exists!")
            
    return render_template('signup.html')

# --- LOGIN ROUTE (UPDATED) ---
@app.route('/login', methods=['GET', 'POST'])
def login():
    error = None
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        conn = get_db_connection()
        # Check against Database now!
        user = conn.execute('SELECT * FROM users WHERE username = ? AND password = ?', (username, password)).fetchone()
        conn.close()

        if user:
            session['logged_in'] = True
            session['username'] = username
            return redirect(url_for('dashboard'))
        else:
            error = "Invalid Username or Password!"
            
    return render_template('login.html', error=error)

# --- LOGOUT ---
@app.route('/logout')
def logout():
    session.pop('logged_in', None)
    return redirect(url_for('login'))

# --- DASHBOARD ---
@app.route('/', methods=['GET', 'POST'])
def dashboard():
    if not session.get('logged_in'):
        return redirect(url_for('login'))

    conn = get_db_connection()
    if request.method == 'POST':
        conn.execute('INSERT INTO sales (store_id, sales_amount, date) VALUES (?, ?, ?)',
                     (request.form['store_id'], request.form['amount'], request.form['date']))
        conn.commit()
        conn.close()
        return redirect(url_for('dashboard'))

    stores = conn.execute('SELECT * FROM stores').fetchall()
    conn.close()
    return render_template('dashboard.html', stores=stores, user=session.get('username'))

# --- BILLBOARD ---
@app.route('/billboard')
def billboard():
    conn = get_db_connection()
    today = datetime.now().strftime("%Y-%m-%d")

    query = '''
        SELECT s.name, s.ad_image_url, SUM(sl.sales_amount) as total_daily_sales
        FROM sales sl
        JOIN stores s ON sl.store_id = s.id
        WHERE sl.date = ?
        GROUP BY sl.store_id
        ORDER BY total_daily_sales ASC
        LIMIT 1
    '''
    result = conn.execute(query, (today,)).fetchone()
    conn.close()

    if result:
        return render_template('billboard.html', store=result)
    else:
        return f"<h1 style='color:white; text-align:center; font-family:sans-serif;'>No Data Entered for {today}</h1>"

if __name__ == '__main__':
    app.run(debug=True)