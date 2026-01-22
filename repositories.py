import sqlite3
from models import Account

class AccountRepository:
    def __init__(self, db_path):
        self.db_path = db_path

    def _get_connection(self):
        return sqlite3.connect(self.db_path)
    
    def create_table(self):
        with self._get_connection() as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS accounts (
                         id INTEGER PRIMARY KEY AUTOINCREMENT,
                         name TEXT NOT NULL,
                         balance REAL DEFAULT 0.0)
            """)

    def create_account(self, name: str, balance: float) -> Account:
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('INSERT INTO accounts (name, balance) VALUES (?, ?)', (name, balance))
            return Account(id=cursor.lastrowid, name=name, balance=balance)
        
    def get_by_id(self, account_id):
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('Select * from accounts WHERE id = ?', (account_id,))
            row = cursor.fetchone()
            if row:
                return Account(id=row[0], name=row[1], balance=row[2])
            return None
        
    def transfer(self, from_id: int, to_id: int, amount: float):
        conn = self._get_connection()
        try:
            cursor = conn.cursor()

            cursor.execute('BEGIN TRANSACTION')
            cursor.execute('UPDATE accounts SET balance = balance - ? WHERE id = ?', (amount, from_id))
            cursor.execute('UPDATE accounts SET balance = balance + ? WHERE id = ?', (amount, to_id))
            
            conn.commit()
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            conn.close()

