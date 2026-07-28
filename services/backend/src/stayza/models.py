"""Import the complete SQLAlchemy metadata graph for migrations and tests."""

from stayza.analytics.models import PublicMarketingMetric
from stayza.audit.models import AuditEvent
from stayza.auth.models import (
    AuthVerificationOutbox,
    AuthVerificationResendCommand,
    MfaMethod,
    PasswordResetToken,
    Session,
    User,
    VerificationToken,
)
from stayza.leads.models import BusinessLead, BusinessLeadAdminEvent, BusinessLeadSubmissionRecord
from stayza.properties.models import Property
from stayza.support.models import SupportAccessGrant, SupportGrantPermission
from stayza.tenancy.models import (
    Membership,
    MembershipInvitation,
    MembershipRole,
    Organization,
    Permission,
    Role,
    RolePermission,
)

__all__ = [
    "AuditEvent",
    "AuthVerificationOutbox",
    "AuthVerificationResendCommand",
    "BusinessLead",
    "BusinessLeadAdminEvent",
    "BusinessLeadSubmissionRecord",
    "Membership",
    "MembershipInvitation",
    "MembershipRole",
    "MfaMethod",
    "Organization",
    "PasswordResetToken",
    "Permission",
    "Property",
    "PublicMarketingMetric",
    "Role",
    "RolePermission",
    "Session",
    "SupportAccessGrant",
    "SupportGrantPermission",
    "User",
    "VerificationToken",
]
