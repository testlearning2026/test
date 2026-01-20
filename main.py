# main.py
from config import DATABASE_URL
from database.connection import DBConnection
from database.repositories.exchange_credentials import ExchangeCredentialsRepository


def main():
    # создаём подключение к БД
    db = DBConnection(DATABASE_URL)

    # создаём репозиторий для работы с ключами биржи
    repo = ExchangeCredentialsRepository(db)

    # пример получения данных по Binance
    exchange_name = "Binance"
    with db.get_session() as session:  # менеджер with для сессии
        data = repo.get_by_exchange_name(exchange_name)
        if data:
            print(f"Данные для {exchange_name}: {data}")
        else:
            print(f"Данные для {exchange_name} не найдены")
        print(db.engine.pool.status())


if __name__ == "__main__":
    main()
