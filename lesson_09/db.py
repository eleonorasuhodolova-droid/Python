import os

from sqlalchemy import create_engine


DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise RuntimeError("Не задана переменная DATABASE_URL")

engine = create_engine(DATABASE_URL)
