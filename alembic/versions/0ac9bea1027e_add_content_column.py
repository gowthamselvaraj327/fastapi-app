"""add content column

Revision ID: 0ac9bea1027e
Revises: 01e435fc2293
Create Date: 2025-09-28 16:00:47.139148

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = "0ac9bea1027e"
down_revision: Union[str, Sequence[str], None] = "01e435fc2293"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column("posts", sa.Column("content", sa.String(), nullable=False))
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column("posts", "content")
    pass
