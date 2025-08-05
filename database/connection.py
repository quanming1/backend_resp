from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

URL = "mysql+pymysql://root:2003210Xx_@139.196.225.204:3306/wp"
engine = create_engine(URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

__all__ = [
    "get_db",
    "Base"
]
