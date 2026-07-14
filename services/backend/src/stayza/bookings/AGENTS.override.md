# Booking Domain Override

- Stay ranges are `[check_in_date, check_out_date)`.
- Active room allocations must not overlap.
- Recheck availability before hold and after expired-hold payment.
- Every transition follows the approved state machine.
- Checked-in stays use early checkout, not cancellation.
- Manual confirmation is allowed only for approved payment modes and permissions.
- No LLM, frontend, or n8n direct writes.
