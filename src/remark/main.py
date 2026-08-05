from remark.database.db import SessionLocal, init_database
from remark.importers.statement import import_statement


def main():
    init_database()

    session = SessionLocal()

    import_statement(
        session,
        "statements/1785061530755.CSV",
    )

    session.close()


if __name__ == "__main__":
    main()
