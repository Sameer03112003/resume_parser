"""add tables

Revision ID: 5e4a02a45c21
Revises: 7d2519489337
Create Date: 2026-01-08 15:49:37.969005

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision: str = '5e4a02a45c21'
down_revision: Union[str, None] = '7d2519489337'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    pass


def downgrade() -> None:
    pass
