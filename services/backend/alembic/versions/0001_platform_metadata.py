"""Create platform migration metadata.

Revision ID: 0001_platform_metadata
Revises:
Create Date: 2026-07-14

"""

from __future__ import annotations

import sqlalchemy as sa
from alembic import op
from sqlalchemy.dialects import postgresql

revision = "0001_platform_metadata"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    platform_metadata = op.create_table(
        "platform_metadata",
        sa.Column("key", sa.Text(), primary_key=True),
        sa.Column("value", postgresql.JSONB(astext_type=sa.Text()), nullable=False),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        schema="public",
    )
    op.bulk_insert(platform_metadata, [{"key": "schema_version", "value": "0001"}])


def downgrade() -> None:
    op.drop_table("platform_metadata", schema="public")
