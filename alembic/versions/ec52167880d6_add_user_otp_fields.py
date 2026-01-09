"""add_user_otp_fields

Revision ID: ec52167880d6
Revises: 5e4a02a45c21
Create Date: 2026-01-09 09:45:45.140777

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision: str = 'ec52167880d6'
down_revision: Union[str, None] = '5e4a02a45c21'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    pass


def downgrade() -> None:
    pass
