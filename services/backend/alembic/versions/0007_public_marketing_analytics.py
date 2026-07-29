"""Add coarse consent-aware public marketing aggregates.

Revision ID: 0007_public_analytics
Revises: 0006_business_leads
Create Date: 2026-07-26
"""

from __future__ import annotations

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

revision: str = "0007_public_analytics"
down_revision: str | Sequence[str] | None = "0006_business_leads"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None

RUNTIME_ROLE = "stayza_app"


def upgrade() -> None:
    op.create_table(
        "public_marketing_metrics",
        sa.Column("metric_day", sa.Date(), nullable=False),
        sa.Column("event_name", sa.Text(), nullable=False),
        sa.Column("route_path", sa.Text(), nullable=False),
        sa.Column("event_count", sa.BigInteger(), server_default=sa.text("1"), nullable=False),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.CheckConstraint(
            "event_count > 0",
            name="ck_public_marketing_metrics_event_count_positive",
        ),
        sa.CheckConstraint(
            "event_name IN "
            "('page_view', 'primary_cta', 'lead_form_started', 'lead_form_submitted')",
            name="ck_public_marketing_metrics_event_name_valid",
        ),
        sa.PrimaryKeyConstraint(
            "metric_day",
            "event_name",
            "route_path",
            name="pk_public_marketing_metrics",
        ),
        schema="public",
    )
    op.create_index(
        "ix_public_marketing_metrics_day",
        "public_marketing_metrics",
        ["metric_day"],
        schema="public",
    )
    op.execute(sa.text("REVOKE ALL ON TABLE public.public_marketing_metrics FROM PUBLIC"))
    op.execute(
        sa.text(
            f"GRANT SELECT, INSERT, UPDATE, DELETE "
            f"ON TABLE public.public_marketing_metrics TO {RUNTIME_ROLE}"
        )
    )


def downgrade() -> None:
    op.drop_index(
        "ix_public_marketing_metrics_day",
        table_name="public_marketing_metrics",
        schema="public",
    )
    op.drop_table("public_marketing_metrics", schema="public")
