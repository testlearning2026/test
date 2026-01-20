from sqlalchemy.orm import Session
from sqlalchemy import text
from database.connection import DBConnection


class ExchangeCredentialsRepository:
    def __init__(self, db: DBConnection):
        self.db = db

    def get_by_exchange_name(self, name: str):
        with self.db.get_session() as session:
            result = session.execute(
                text("SELECT * FROM exchange_credentials WHERE exchange_name = :name"),
                {"name": name}
            ).mappings().fetchone()  # <--- вот тут добавили .mappings()

            return dict(result) if result else None
