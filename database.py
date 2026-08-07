import sqlite3

class VaultDB:
    def __init__(self, db_name="dankabi_vault.db"):
        self.conn = sqlite3.connect(db_name)
        self.create_tables()

    def create_tables(self):
        cursor = self.conn.cursor()
        # Teburin Notes
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS notes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                content BLOB NOT NULL
            )
        ''')
        # Teburin Media (Hotuna, Bidiyo, da Audio)
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS media (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                file_name TEXT NOT NULL,
                media_type TEXT NOT NULL,
                encrypted_path TEXT NOT NULL
            )
        ''')
        self.conn.commit()

    def add_note(self, title: str, encrypted_content: bytes):
        cursor = self.conn.cursor()
        cursor.execute("INSERT INTO notes (title, content) VALUES (?, ?)", (title, encrypted_content))
        self.conn.commit()

    def get_all_notes(self):
        cursor = self.conn.cursor()
        cursor.execute("SELECT id, title, content FROM notes")
        return cursor.fetchall()

    def add_media(self, file_name: str, media_type: str, encrypted_path: str):
        cursor = self.conn.cursor()
        cursor.execute("INSERT INTO media (file_name, media_type, encrypted_path) VALUES (?, ?, ?)", 
                       (file_name, media_type, encrypted_path))
        self.conn.commit()

    def get_media_by_type(self, media_type: str):
        cursor = self.conn.cursor()
        cursor.execute("SELECT id, file_name, encrypted_path FROM media WHERE media_type = ?", (media_type,))
        return cursor.fetchall()
        
