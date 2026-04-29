import sqlite3

def init_db():
    conn = sqlite3.connect("leads.db")
    c = conn.cursor()

    c.execute("""
    CREATE TABLE IF NOT EXISTS leads (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        rating REAL,
        reviews INTEGER,
        phone TEXT,
        website TEXT,
        address TEXT,
        category TEXT,
        city TEXT,
        notes TEXT,
        url TEXT UNIQUE
    )
    """)

    conn.commit()
    conn.close()

def save_lead(data):
    conn = sqlite3.connect("leads.db")
    c = conn.cursor()

    try:
        c.execute("""
        INSERT INTO leads (name, rating, reviews, phone, website, url, address, category, city)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            data["name"],
            data["rating"],
            data["reviews"],
            data["phone"],
            data["website"],
            data["url"],
            data["address"],
            data["category"],
            data["city"]
        ))

        conn.commit()
        print("💾 Saved to DB")

    except sqlite3.IntegrityError:
        print("⚠️ Duplicate skipped")

    conn.close()

def get_leads(limit=20, min_reviews=50):
    conn = sqlite3.connect("leads.db")
    c = conn.cursor()

    c.execute("""
    SELECT name, rating, reviews, phone, website, url, address, category, city
    FROM leads
    WHERE reviews >= ?
    ORDER BY reviews DESC
    LIMIT ?
    """, (min_reviews, limit))

    rows = c.fetchall()
    conn.close()

    return rows

def delete_lead_by_url(url):
    import sqlite3
    conn = sqlite3.connect("leads.db")
    cur = conn.cursor()

    cur.execute("DELETE FROM leads WHERE url = ?", (url,))
    conn.commit()

    print(f"🗑️ Deleted → {url}")

    conn.close()

def clear_all_leads():
    import sqlite3
    conn = sqlite3.connect("leads.db")
    cur = conn.cursor()

    cur.execute("DELETE FROM leads")
    conn.commit()

    print("💣 All leads deleted")

    conn.close()