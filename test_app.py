import unittest
import app


class Tests(unittest.TestCase):
    def test_inbox(self):
        import sqlite3
        db = sqlite3.connect(":memory:")
        self.addCleanup(db.close)
        self.assertEqual(app.receive(db, "", "add"), 400)
        self.assertEqual(app.receive(db, "a", "add"), 202)
        self.assertEqual(app.receive(db, "a", "add"), 200)
        self.assertEqual(app.receive(db, "a", "remove"), 409)
        self.assertEqual(db.execute("SELECT * FROM inbox").fetchall(), [("a","add")])
