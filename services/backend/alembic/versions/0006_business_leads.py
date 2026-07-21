"""Add business leads table for pre-revenue lead qualification.

Revision ID: 0006_business_leads
Revises: 0005_support_audit_boundary
Create Date: 2026-07-21
"""

from __future__ import annotations

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op
from sqlalchemy.dialects import postgresql

revision: str = "0006_business_leads"
down_revision: str | Sequence[str] | None = "0005_support_audit_boundary"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None

RUNTIME_ROLE = "stayza_app"


def upgrade() -> None:
    op.create_table(
        "business_leads",
        sa.Column(
            "id",
            postgresql.UUID(as_uuid=True),
            server_default=sa.text("gen_random_uuid()"),
            nullable=False,
        ),
        sa.Column("hotel_name", sa.String(length=255), nullable=False),
        sa.Column("contact_name", sa.String(length=255), nullable=False),
        sa.Column("email", sa.String(length=255), nullable=False),
        sa.Column("phone", sa.String(length=50), nullable=False),
        sa.Column("city", sa.String(length=100), nullable=False),
        sa.Column("property_type", sa.String(length=50), nullable=False),
        sa.Column("room_count", sa.Integer(), nullable=False),
        sa.Column("current_pms", sa.String(length=100), nullable=True),
        sa.Column("consent_given", sa.Boolean(), server_default=sa.text("true"), nullable=False),
        sa.Column(
            "consent_timestamp",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.Column("lead_source", sa.String(length=50), nullable=False),
        sa.Column("status", sa.String(length=50), server_default="new", nullable=False),
        sa.Column("notes", sa.Text(), nullable=True),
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
        sa.PrimaryKeyConstraint("id", name=op.f("pk_business_leads")),
        schema="public",
    )

    op.create_index(
        op.f("ix_business_leads_email"),
        "business_leads",
        ["email"],
        unique=False,
        schema="public",
    )
    op.create_index(
        op.f("ix_business_leads_lead_source"),
        "business_leads",
        ["lead_source"],
        unique=False,
        schema="public",
    )
    op.create_index(
        op.f("ix_business_leads_status"),
        "business_leads",
        ["status"],
        unique=False,
        schema="public",
    )

    op.execute(sa.text(f"GRANT SELECT, INSERT, UPDATE ON public.business_leads TO {RUNTIME_ROLE}"))


def downgrade() -> None:
    op.drop_index(op.f("ix_business_leads_status"), table_name="business_leads", schema="public")
    op.drop_index(
        op.f("ix_business_leads_lead_source"), table_name="business_leads", schema="public"
    )
    op.drop_index(op.f("ix_business_leads_email"), table_name="business_leads", schema="public")
    op.drop_table("business_leads", schema="public")
