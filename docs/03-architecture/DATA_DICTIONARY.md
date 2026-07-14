# Data Dictionary

| Entity | Purpose | Classification | Tenant scope |
|---|---|---|---|
| Organization | Commercial tenant owning properties | Confidential | organization_id |
| Property | One hotel or equivalent location | Confidential | organization_id/property_id |
| Membership | User access to organization/property | Sensitive | organization_id |
| RoomType | Sellable category and capacity | Internal | property_id |
| Room | Physical room | Internal | property_id |
| RoomBlock | Time-bound unsellable period | Internal | property_id |
| RatePlan | Price and payment rules | Confidential | property_id |
| TaxRule | Tax calculation rule | Confidential | property_id |
| PolicyVersion | Published hotel rule | Confidential | property_id |
| KnowledgeItem | Approved property answer | Internal | property_id |
| Guest | Guest profile and contact | Sensitive | organization_id |
| Enquiry | Booking-related interest | Sensitive | property_id |
| Reservation | Stay contract and snapshot | Sensitive | property_id |
| RoomAllocation | Protected room/date assignment | Confidential | property_id |
| Hold | Temporary allocation expiry | Confidential | property_id |
| PaymentIntent | Expected guest payment | Sensitive | property_id |
| PaymentTransaction | Normalized provider result | Sensitive | property_id |
| Subscription | StayZa plan state | Confidential | organization_id/property_id |
| Call | Voice session metadata | Sensitive | property_id |
| Transcript | Call text | Sensitive/Restricted | property_id |
| HandoffRequest | AI-to-human transfer | Sensitive | property_id |
| Message | Guest/staff communication | Sensitive | property_id |
| AutomationSetting | Workflow preference | Internal | property_id |
| OutboxEvent | Reliable domain event | Confidential | organization_id/property_id |
| UsageRecord | Metered provider consumption | Confidential | organization_id/property_id |
| AuditEvent | Immutable action record | Sensitive | organization_id/property_id |
| DocumentFile | Guest identity/support file | Restricted | property_id |

## Data rules

- UUID identifiers.
- UTC timestamps; property-local stay dates.
- Money in minor units.
- Phone normalized and protected.
- Provider IDs unique within provider scope.
- Restricted data excluded from ordinary logs and analytics.
- Database constraints complement domain validation.
