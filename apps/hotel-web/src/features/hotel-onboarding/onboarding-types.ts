export type StepCode = "PROPERTY_DETAILS" | "ROOM_SETUP" | "POLICIES" | "REVIEW" | "SUBMIT";

export interface OnboardingStep {
  code: StepCode;
  label: string;
  description: string;
}
