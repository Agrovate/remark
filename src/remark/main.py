from remark.database.db import Base, engine, SessionLocal
from remark.database import models


def init_database():
    Base.metadata.create_all(engine)


def main():
    init_database()
    session = SessionLocal()
    new_person = models.Statement(name="nishant")
    session.add(new_person)
    session.commit()


if __name__ == "__main__":
    main()
