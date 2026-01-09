"""add_otp_fields

Revision ID: d712b9daa40d
Revises: ec52167880d6
Create Date: 2026-01-09 10:09:38.366913

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision: str = 'd712b9daa40d'
down_revision: Union[str, None] = 'ec52167880d6'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    pass


def downgrade() -> None:
    pass
