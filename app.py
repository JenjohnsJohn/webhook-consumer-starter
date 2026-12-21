def receive(db, event_id, topic):
    if not all(isinstance(s, str) and 0 < len(s.strip()) <= 128 and s == s.strip()
               for s in (event_id, topic)):
        return 400
    with db:
        db.execute("CREATE TABLE IF NOT EXISTS inbox "
                   "(id TEXT PRIMARY KEY, topic TEXT NOT NULL)")
        cur = db.execute("INSERT INTO inbox VALUES (?, ?) ON CONFLICT(id) DO NOTHING",
                         (event_id, topic))
        if cur.rowcount:
            return 202
        existing, = db.execute("SELECT topic FROM inbox WHERE id=?", (event_id,)).fetchone()
        return 200 if existing == topic else 409
