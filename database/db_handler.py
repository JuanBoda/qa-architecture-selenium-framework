import psycopg2

from config.config import db_config


class DatabaseHandler:
    """
    Handles PostgreSQL connections and queries used by the test suite.
    """

    def __init__(self):
        self.conn = psycopg2.connect(
            host=db_config.host,
            database=db_config.name,
            user=db_config.user,
            password=db_config.password,
            port=db_config.port,
        )
        self.cur = self.conn.cursor()

    def execute(self, query, params=None, commit=False):
        self.cur.execute(query, params)
        if commit:
            self.conn.commit()
        return self.cur.rowcount

    def fetch_all(self, query, params=None):
        self.cur.execute(query, params)
        return self.cur.fetchall()

    def fetch_one(self, query, params=None):
        self.cur.execute(query, params)
        return self.cur.fetchone()

    def close(self):
        self.cur.close()
        self.conn.close()
