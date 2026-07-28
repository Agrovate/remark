from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker


DATABASE_URL = "sqlite:///data/ledger.db"


class Base(DeclarativeBase):
    pass


engine = create_engine(DATABASE_URL)


SessionLocal = sessionmaker(
    bind=engine,
)

def init_database():
    Base.metadata.create_all(engine)
