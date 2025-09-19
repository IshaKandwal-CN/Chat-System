"""add parent_id to messages

Revision ID: 4fd5eda71954
Revises: ca82b1efca25
Create Date: 2025-09-15 13:27:52.255216

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '4fd5eda71954'
down_revision: Union[str, Sequence[str], None] = 'ca82b1efca25'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column('messages', sa.Column('parent_id', sa.Integer(), nullable=True))
    op.create_foreign_key(
        "fk_messages_parent",
        "messages",
        "messages",
        ["parent_id"],
        ["id"],
    )

def downgrade() -> None:
    op.drop_constraint("fk_messages_parent", "messages", type_="foreignkey")
    op.drop_column("messages", "parent_id")
