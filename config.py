import os
from dotenv import load_dotenv

# Загружаем переменные из .env
load_dotenv()

# ======================
# APP
# ======================

ENV = os.getenv("ENV", "dev")
DEBUG = ENV != "prod"

# ======================
# DATABASE
# ======================

DB_TYPE = os.getenv("DB_TYPE", "mysql")
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = os.getenv("DB_PORT", "3306")
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")

# Проверка обязательных параметров
if not DB_NAME:
    raise RuntimeError("DB_NAME is not set in .env")

if not DB_USER:
    raise RuntimeError("DB_USER is not set in .env")

if not DB_PASSWORD:
    raise RuntimeError("DB_PASSWORD is not set in .env")

# Строка подключения для SQLAlchemy
DATABASE_URL = f"{DB_TYPE}+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

# ======================
# EXCHANGES
# ======================

#BINANCE_API_KEY = os.getenv("BINANCE_API_KEY")
#BINANCE_API_SECRET = os.getenv("BINANCE_API_SECRET")

#BITGET_API_KEY = os.getenv("BITGET_API_KEY")
#BITGET_API_SECRET = os.getenv("BITGET_API_SECRET")
