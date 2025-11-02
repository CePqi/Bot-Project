from sqlalchemy import String, Integer, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .base import Base
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .user import Users
    from .table import Table


class BusyTable(Base):
    __tablename__ = "busy_tables"

    user_id: Mapped[int] = mapped_column(Integer, ForeignKey("users.id"))
    table_id: Mapped[int] = mapped_column(Integer, ForeignKey("tables.id"))

    user: Mapped["Users"] = relationship("Users", back_populates="user_tables")
    table: Mapped["Table"] = relationship("Table", back_populates="busy_tables")

    def __repr__(self) -> str:
        return f"<BusesTable {self.id}> <{self.user_id}> <{self.user}> <{self.table}> <{self.table_id}>"
