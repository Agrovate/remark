from datetime import date, datetime
from decimal import Decimal

from remark.database.db import Base, engine, SessionLocal
from remark.database.models import Transaction, Statement


def init_database():
    Base.metadata.create_all(engine)


def main():
    init_database()
    session = SessionLocal()
    statement = Statement(
        start_date=date(2026, 7, 1),
        end_date=date(2026, 7, 31),
        opening_balance=Decimal("15000.00"),
        closing_balance=Decimal("20750.50"),
        source_filename="1785061530755.CSV",
    )

    statement.transactions = [
        Transaction(
            transaction_sequence=1,
            transaction_date=date(2026, 7, 2),
            value_date=datetime(2026, 7, 2, 10, 30),
            cheque_no=None,
            description="Salary Credit",
            branch_code="001",
            debit=None,
            credit=Decimal("10000.00"),
            counterparty_name="ABC Technologies",
        ),
        Transaction(
            transaction_sequence=2,
            transaction_date=date(2026, 7, 5),
            value_date=datetime(2026, 7, 5, 13, 45),
            cheque_no=None,
            description="Amazon Purchase",
            branch_code="301",
            debit=Decimal("1250.50"),
            credit=None,
            counterparty_name="Amazon",
        ),
        Transaction(
            transaction_sequence=3,
            transaction_date=date(2026, 7, 8),
            value_date=datetime(2026, 7, 8, 18, 10),
            cheque_no=None,
            description="ATM Withdrawal",
            branch_code="105",
            debit=Decimal("3000.00"),
            credit=None,
            counterparty_name="ATM",
        ),
        Transaction(
            transaction_sequence=4,
            transaction_date=date(2026, 7, 15),
            value_date=datetime(2026, 7, 15, 9, 15),
            cheque_no=None,
            description="Interest Credit",
            branch_code=None,
            debit=None,
            credit=Decimal("1.00"),
            counterparty_name="Bank Interest",
        ),
    ]

    session.add(statement)
    session.commit()
    session.close()


if __name__ == "__main__":
    main()
