import { OnboardingStep } from "./onboarding-types";

export const ONBOARDING_STEPS = [
  {
    code: "PROPERTY_DETAILS",
    label: "Property Details",
    description: "Provide the name, location, and basic details of your property.",
  },
  {
    code: "ROOM_SETUP",
    label: "Room Setup",
    description: "Configure buildings, wings, floors, and rooms.",
  },
  {
    code: "POLICIES",
    label: "Policies",
    description: "Set up check-in/out times, ID requirements, and guest policies.",
  },
  {
    code: "REVIEW",
    label: "Review",
    description: "Verify your entered property configuration details.",
  },
  {
    code: "SUBMIT",
    label: "Submit",
    description: "Complete configurations and submit for platform readiness check.",
  },
] as const satisfies readonly OnboardingStep[];
