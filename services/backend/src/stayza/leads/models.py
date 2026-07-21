from __future__ import annotations

from datetime import datetime

from sqlalchemy import Boolean, DateTime, Integer, String, Text, text
from sqlalchemy.orm import Mapped, mapped_column
from stayza.infrastructure.models import Base, TimestampMixin, UUIDPrimaryKeyMixin


class BusinessLead(Base, UUIDPrimaryKeyMixin, TimestampMixin):
    __tablename__ = "business_leads"

    hotel_name: Mapped[str] = mapped_column(String(255), nullable=False)
    contact_name: Mapped[str] = mapped_column(String(255), nullable=False)
    email: Mapped[str] = mapped_column(String(255), nullable=False, index=True)
    phone: Mapped[str] = mapped_column(String(50), nullable=False)
    city: Mapped[str] = mapped_column(String(100), nullable=False)
    property_type: Mapped[str] = mapped_column(String(50), nullable=False)
    room_count: Mapped[int] = mapped_column(Integer, nullable=False)
    current_pms: Mapped[str | None] = mapped_column(String(100), nullable=True)
    consent_given: Mapped[bool] = mapped_column(
        Boolean, nullable=False, server_default=text("true")
    )
    consent_timestamp: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, server_default=text("now()")
    )
    lead_source: Mapped[str] = mapped_column(String(50), nullable=False, index=True)
    status: Mapped[str] = mapped_column(
        String(50), nullable=False, server_default=text("'new'"), index=True
    )
    notes: Mapped[str | None] = mapped_column(Text, nullable=True)
