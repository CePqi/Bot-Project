from sqlalchemy.orm import Mapped, relationship, mapped_column
from .base import Base
from sqlalchemy import String
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .busy_tables import BusyTable


class Users(Base):
    __tablename__ = "users"

    first_name: Mapped[str] = mapped_column(String, nullable=False)
    last_name: Mapped[str] = mapped_column(String, nullable=True)
    username: Mapped[str] = mapped_column(String, nullable=False, unique=True)

    user_tables: Mapped[list["BusyTable"]] = relationship(
        "BusyTable", back_populates="user_tables", cascade="all, delete-orphan"
    )

    def __repr__(self) -> str:
        return f"<Users {self.id}> <{self.user_tables}>"
