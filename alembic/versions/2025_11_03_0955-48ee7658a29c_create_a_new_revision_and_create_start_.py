"""create a new revision and create start_router logic

Revision ID: 48ee7658a29c
Revises: 522faa6c7e8b
Create Date: 2025-11-03 09:55:47.720287

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = "48ee7658a29c"
down_revision: Union[str, Sequence[str], None] = "522faa6c7e8b"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    pass


def downgrade() -> None:
    pass
