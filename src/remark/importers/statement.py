from datetime import datetime
from decimal import Decimal

import pandas as pd

from remark.database.models import Statement, Transaction


def clean_cell(value):
    if pd.isna(value):
        return None

    if isinstance(value, str):
        value = value.strip()

        if value.startswith('="') and value.endswith('"'):
            value = value[2:-1]

        value = value.strip('"')

        if value == "":
            return None

    return value


def get_header_line(file: str) -> int:
    with open(file, encoding="utf-8-sig") as f:
        for line_no, line in enumerate(f):
            if line.startswith("Txn Date"):
                return line_no

    raise ValueError("Transaction table not found.")


def get_metadata(file: str) -> dict[str, str]:
    metadata = {}

    with open(file, encoding="utf-8-sig") as f:
        for line in f:
            line = line.strip()

            if line.startswith("Txn Date"):
                break

            if not line:
                continue

            parts = [part.strip() for part in line.split(",", maxsplit=1)]

            if len(parts) != 2:
                continue

            key, value = parts
            value = clean_cell(value)
            if key:
                metadata[key] = value

    return metadata


def get_dataframe(file: str) -> pd.DataFrame:
    header_line = get_header_line(file)

    df = pd.read_csv(file, skiprows=header_line)

    df = df.map(clean_cell)

    df = df.loc[:, ~df.columns.str.startswith("Unnamed")]

    return df


def parse_money(value):
    if value is None or pd.isna(value):
        return None

    if not isinstance(value, str):
        return Decimal(str(value))

    value = (
        value.replace("Rs.", "")
             .replace(",", "")
             .strip()
    )

    return Decimal(value)

def parse_transaction_date(value):
    return datetime.strptime(
        value,
        "%d-%m-%Y %H:%M:%S",
    )


def parse_value_date(value):
    return datetime.strptime(
        value,
        "%d %b %Y",
    ).date()

def import_statement(session, file: str):
    metadata = get_metadata(file)

    df = get_dataframe(file)

    searched = metadata["Searched By"].replace("From ", "").split(" To ")

    statement = Statement(
        start_date=datetime.strptime(
            searched[0],
            "%d %b %Y",
        ).date(),

        end_date=datetime.strptime(
            searched[1],
            "%d %b %Y",
        ).date(),

        opening_balance=parse_money(
            metadata["Opening Balance"]
        ),

        closing_balance=parse_money(
            metadata["Closing Balance"]
        ),

        source_filename=file.split("/")[-1],
    )
    for transaction_sequence, (_, row) in enumerate(
        df.iterrows(),
        start=1,
    ):
        statement.transactions.append(
            Transaction(
                transaction_sequence=transaction_sequence,

                transaction_date=parse_transaction_date(
                    row["Txn Date"]
                ),

                value_date=parse_value_date(
                    row["Value Date"]
                ),

                cheque_no=row["Cheque No."],

                description=row["Description"],

                branch_code=row["Branch Code"],

                debit=parse_money(
                    row["Debit"]
                ),

                credit=parse_money(
                    row["Credit"]
                ),

                statement_balance=parse_money(
                    row["Balance"]
                ),

                counterparty_name=None,
            )
        )
    session.add(statement)

    session.commit()
