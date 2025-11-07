from sqlalchemy import Integer, ForeignKey
from sqlalchemy.types import Date
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .base import Base
from datetime import date
from typing import TYPE_CHECKING
from sqlalchemy.types import BigInteger

if TYPE_CHECKING:
    from .user import Users
    from .table import Table


class BusyTable(Base):
    __tablename__ = "busy_tables"

    user_id: Mapped[int] = mapped_column(BigInteger, ForeignKey("users.id"))
    table_id: Mapped[int] = mapped_column(Integer, ForeignKey("tables.id"))
    data: Mapped[date] = mapped_column(Date, nullable=False)

    user: Mapped["Users"] = relationship("Users", back_populates="user_tables")
    table: Mapped["Table"] = relationship("Table", back_populates="order_table")

    def __repr__(self) -> str:
        return f"<BusesTable {self.id}> <{self.user_id}> <{self.user}> <{self.table}> <{self.table_id}>"
