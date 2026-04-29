"""create officer  table

Revision ID: febfaa94c113
Revises: 713b1761dbeb
Create Date: 2026-03-24 17:17:21.323486

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'febfaa94c113'
down_revision: Union[str, Sequence[str], None] = '713b1761dbeb'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
