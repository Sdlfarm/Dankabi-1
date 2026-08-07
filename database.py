import sqlite3

class VaultDB:
    def __init__(self, db_name="dankabi_vault.db"):
        self.conn = sqlite3.connect(db_name)
        self.create_tables()

    def create_tables(self):
        cursor = self.conn.cursor()
        # Teburin adana rubutun sirri (Notes)
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS notes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                content BLOB NOT NULL
            )
        ''')
        self.conn.commit()

    def add_note(self, title: str, encrypted_content: bytes):
        """Adana sabon rubutu na sirri da aka garkame (encrypted)"""
        cursor = self.conn.cursor()
        cursor.execute("INSERT INTO notes (title, content) VALUES (?, ?)", (title, encrypted_content))
        self.conn.commit()

    def get_all_notes(self):
        """Dawo da duk rubuce-rubucen sirri"""
        cursor = self.conn.cursor()
        cursor.execute("SELECT id, title, content FROM notes")
        return cursor.fetchall()
      
