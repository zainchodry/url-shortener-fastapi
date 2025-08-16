from sqlalchemy.orm import declarative_base, sessionmaker
from sqlalchemy import create_engine

SQLALCHEMY_DATABASE_URI = "sqlite:///shortner.db"

engine = create_engine(SQLALCHEMY_DATABASE_URI, connect_args={"check_same_thread":False})
Base = declarative_base()

SessionLocal = sessionmaker(bind = engine, autoflush=False, autocommit = False)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


