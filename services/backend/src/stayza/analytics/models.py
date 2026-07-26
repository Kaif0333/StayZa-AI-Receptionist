from __future__ import annotations

from datetime import date, datetime

from sqlalchemy import BigInteger, CheckConstraint, Date, DateTime, Index, Text, text
from sqlalchemy.orm import Mapped, mapped_column

from stayza.infrastructure.models import Base


class PublicMarketingMetric(Base):
    """A coarse aggregate counter. No visitor or request record is retained."""

    __tablename__ = "public_marketing_metrics"
    __table_args__ = (
        CheckConstraint("event_count > 0", name="event_count_positive"),
        CheckConstraint(
            "event_name IN "
            "('page_view', 'primary_cta', 'lead_form_started', 'lead_form_submitted')",
            name="event_name_valid",
        ),
        Index("ix_public_marketing_metrics_day", "metric_day"),
    )

    metric_day: Mapped[date] = mapped_column(Date, primary_key=True)
    event_name: Mapped[str] = mapped_column(Text, primary_key=True)
    route_path: Mapped[str] = mapped_column(Text, primary_key=True)
    event_count: Mapped[int] = mapped_column(BigInteger, nullable=False, server_default=text("1"))
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, server_default=text("now()")
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, server_default=text("now()")
    )
