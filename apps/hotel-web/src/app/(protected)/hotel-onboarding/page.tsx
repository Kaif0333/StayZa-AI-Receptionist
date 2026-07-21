"use client";

import React from "react";

import { HotelOnboarding } from "../../../features/hotel-onboarding/hotel-onboarding";
import { OnboardingProvider } from "../../../features/hotel-onboarding/onboarding-provider";

export default function HotelOnboardingPage() {
  return (
    <OnboardingProvider>
      <HotelOnboarding />
    </OnboardingProvider>
  );
}
