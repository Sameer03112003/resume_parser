"""add otp fields to users

Revision ID: 100e3721cf31
Revises: d712b9daa40d
Create Date: 2026-01-09 10:18:02.712856

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision: str = '100e3721cf31'
down_revision: Union[str, None] = 'd712b9daa40d'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    pass


def downgrade() -> None:
    pass
