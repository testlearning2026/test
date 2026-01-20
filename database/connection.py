from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session

class DBConnection:
    def __init__(self, database_url: str):
        """
        database_url пример:
        mysql+pymysql://user:password@localhost:3306/arb_bot
        """
        self.engine = create_engine(
            database_url,
            pool_pre_ping=True,   # проверка соединения
            pool_recycle=3600     # защита от отвалов
        )

        self._session_factory = sessionmaker(
            bind=self.engine,
            autoflush=False,
            autocommit=False,
        )

        self.session: Session | None = None  # для контекста

    def get_session(self) -> Session:
        """
        Возвращает новую сессию БД
        """
        return self._session_factory()

    # ---------------------------
    # Контекстный менеджер
    # ---------------------------
    def __enter__(self) -> Session:
        self.session = self.get_session()
        return self.session

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.session:
            if exc_type:
                self.session.rollback()
            else:
                self.session.commit()
            self.session.close()
