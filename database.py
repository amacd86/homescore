import sqlite3

DB = 'homescore.db'

def init_db():
    conn = sqlite3.connect(DB)
    conn.execute('''CREATE TABLE IF NOT EXISTS properties (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        address TEXT NOT NULL,
        town TEXT NOT NULL,
        price INTEGER NOT NULL,
        location_score INTEGER DEFAULT 5,
        condition_score INTEGER DEFAULT 5,
        layout_score INTEGER DEFAULT 5,
        value_score INTEGER DEFAULT 5,
        gut_score INTEGER DEFAULT 5,
        notes TEXT,
        date_seen TEXT,
        status TEXT DEFAULT 'seen'
    )''')
    conn.commit()
    conn.close()

def get_all_properties():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    props = conn.execute('''
        SELECT *,
        (location_score + condition_score + layout_score + value_score + gut_score) as total
        FROM properties
        ORDER BY total DESC
    ''').fetchall()
    conn.close()
    return props

def add_property(form):
    conn = sqlite3.connect(DB)
    conn.execute('''INSERT INTO properties
        (address, town, price, location_score, condition_score,
         layout_score, value_score, gut_score, notes, date_seen, status)
        VALUES (?,?,?,?,?,?,?,?,?,?,?)''',
        (
            form['address'],
            form['town'],
            int(form['price']),
            int(form['location']),
            int(form['condition']),
            int(form['layout']),
            int(form['value']),
            int(form['gut']),
            form['notes'],
            form['date_seen'],
            form.get('status', 'seen')
        ))
    conn.commit()
    conn.close()

def get_property(id):
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    prop = conn.execute('SELECT * FROM properties WHERE id=?', (id,)).fetchone()
    conn.close()
    return prop

def update_property(id, form):
    conn = sqlite3.connect(DB)
    conn.execute('''UPDATE properties SET
        address=?, town=?, price=?, location_score=?, condition_score=?,
        layout_score=?, value_score=?, gut_score=?, notes=?, date_seen=?, status=?
        WHERE id=?''',
        (
            form['address'],
            form['town'],
            int(form['price']),
            int(form['location']),
            int(form['condition']),
            int(form['layout']),
            int(form['value']),
            int(form['gut']),
            form['notes'],
            form['date_seen'],
            form.get('status', 'seen'),
            id
        ))
    conn.commit()
    conn.close()

def delete_property(id):
    conn = sqlite3.connect(DB)
    conn.execute('DELETE FROM properties WHERE id=?', (id,))
    conn.commit()
    conn.close()