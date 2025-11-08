from datetime import datetime
from sqlalchemy.types import INTEGER, DateTime
from sqlalchemy.orm import DeclarativeBase, declared_attr, Mapped, mapped_column
from sqlalchemy import func


class Base(DeclarativeBase):
    __abstract__ = True

    id: Mapped[int] = mapped_column(INTEGER, primary_key=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime, server_default=func.now(), default=func.now()
    )
    update_at: Mapped[datetime] = mapped_column(
        DateTime, server_default=func.now(), default=func.now(), onupdate=func.now()
    )

    @classmethod
    @declared_attr
    def __tablename__(cls) -> str:
        return f"{cls.__name__.lower()}s"
