"""create users table

Revision ID: 3685f798e316
Revises: febfaa94c113
Create Date: 2026-03-24 17:18:58.853395

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '3685f798e316'
down_revision: Union[str, Sequence[str], None] = 'febfaa94c113'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
