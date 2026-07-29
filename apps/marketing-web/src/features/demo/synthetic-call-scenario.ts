export type SyntheticStepKind = "guest" | "assistant" | "system" | "handoff";

export interface SyntheticCallStep {
  id: string;
  label: string;
  speaker: string;
  kind: SyntheticStepKind;
  text: string;
  systemNote: string;
}

export const syntheticCallScenario: readonly SyntheticCallStep[] = [
  {
    id: "guest-enquiry",
    label: "Enquiry received",
    speaker: "Synthetic guest",
    kind: "guest",
    text: "Do you have one Deluxe Room for two adults for tomorrow night?",
    systemNote: "No real phone number, recording, or guest is used.",
  },
  {
    id: "assistant-clarifies",
    label: "Critical details clarified",
    speaker: "StayZa conversation layer",
    kind: "assistant",
    text: "I will check the sample property system for one Deluxe Room, two adults, for tomorrow night.",
    systemNote:
      "The conversation layer repeats the requested room, occupancy, and date before any action.",
  },
  {
    id: "availability-check",
    label: "Availability checked",
    speaker: "Deterministic availability simulator",
    kind: "system",
    text: "A synthetic Deluxe Room is available at ₹3,500 including the sample taxes configured for this demonstration.",
    systemNote:
      "Availability and price come from a deterministic fixture, never from model memory.",
  },
  {
    id: "guest-confirmation",
    label: "Guest confirms the summary",
    speaker: "Synthetic guest",
    kind: "guest",
    text: "Yes, those details are correct. Please continue on WhatsApp.",
    systemNote:
      "The demonstration assumes explicit confirmation and contact-channel consent.",
  },
  {
    id: "temporary-hold",
    label: "Temporary hold prepared",
    speaker: "Deterministic hold simulator",
    kind: "system",
    text: "A short-lived synthetic hold is prepared. This is not a confirmed booking.",
    systemNote:
      "PostgreSQL would protect inventory in a later accepted milestone; this preview changes no data.",
  },
  {
    id: "whatsapp-continuation",
    label: "Continuation prepared",
    speaker: "Messaging simulator",
    kind: "assistant",
    text: "A synthetic WhatsApp booking summary and sample payment option are prepared for the demonstrated number.",
    systemNote:
      "No WhatsApp provider, message, phone number, payment link, or credential is used.",
  },
  {
    id: "verified-event",
    label: "Provider event evaluated",
    speaker: "Payment-event simulator",
    kind: "system",
    text: "A signed synthetic provider event matches the expected amount, currency, property, and idempotency key.",
    systemNote:
      "A screenshot or conversational claim could never confirm payment.",
  },
  {
    id: "safe-completion",
    label: "Synthetic journey completed",
    speaker: "Booking simulator",
    kind: "handoff",
    text: "The simulator records a synthetic confirmation. A real journey would still depend on accepted booking, payment, provider, and hotel controls.",
    systemNote:
      "This outcome is demonstration data only and is not a hotel reservation.",
  },
] as const;
