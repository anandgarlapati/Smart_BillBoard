import sqlite3

def init_db():
    conn = sqlite3.connect('mall_data.db')
    c = conn.cursor()

    # 1. Clean Slate
    c.execute('DROP TABLE IF EXISTS sales')
    c.execute('DROP TABLE IF EXISTS stores')
    c.execute('DROP TABLE IF EXISTS users') # New Table

    # 2. Create Tables
    c.execute('''CREATE TABLE stores (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    ad_image_url TEXT NOT NULL,
                    category TEXT
                )''')

    c.execute('''CREATE TABLE sales (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    store_id INTEGER,
                    sales_amount REAL,
                    date TEXT,
                    FOREIGN KEY (store_id) REFERENCES stores (id)
                )''')
    
    # NEW: User Table
    c.execute('''CREATE TABLE users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username TEXT UNIQUE NOT NULL,
                    password TEXT NOT NULL
                )''')

    # 3. Add Data
    stores = [
        ('Nike Store', 'https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=800&q=80', 'Sports'),
        ('Zara Fashion', 'https://images.unsplash.com/photo-1445205170230-053b83016050?w=800&q=80', 'Fashion'),
        ('Burger King', 'https://images.unsplash.com/photo-1571091718767-18b5b1457add?w=800&q=80', 'Food'),
        ('Apple iStore', 'https://images.unsplash.com/photo-1511385348-a52b4a160dc2?w=800&q=80', 'Electronics'),
        ('Starbucks', 'https://images.unsplash.com/photo-1509042239860-f550ce710b93?w=800&q=80', 'Cafe'),
        ('Sephora', 'https://images.unsplash.com/photo-1596462502278-27bfdd403348?w=800&q=80', 'Beauty')
    ]
    c.executemany('INSERT INTO stores (name, ad_image_url, category) VALUES (?, ?, ?)', stores)

    # Add default admin
    c.execute('INSERT INTO users (username, password) VALUES (?, ?)', ('admin', 'admin123'))

    conn.commit()
    conn.close()
    print("Database Updated! Users table created.")

if __name__ == '__main__':
    init_db()