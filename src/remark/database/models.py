from sqlalchemy.orm import Mapped, mapped_column
from remark.database.db import Base
from sqlalchemy import Integer, String, Float, Column, ForeignKey


class Statement(Base):
    __tablename__ = "statements"
    id = Column(Integer, primary_key = True)
    name = Column(String, nullable = False)

class Transaction(Base):
    __tablename__ = "transactions"

    id = Column(Integer, primary_key = True)
    name = Column(String, nullable = False)
