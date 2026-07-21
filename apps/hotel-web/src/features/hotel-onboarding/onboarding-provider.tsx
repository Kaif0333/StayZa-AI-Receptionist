"use client";

import React, { createContext, useCallback, useContext, useState, type ReactNode } from "react";

import { ONBOARDING_STEPS } from "./onboarding-steps";
import type { OnboardingStep } from "./onboarding-types";

interface OnboardingContextValue {
  currentStepIndex: number;
  currentStep: OnboardingStep;
  steps: readonly OnboardingStep[];
  goToNext: () => void;
  goToPrevious: () => void;
  goToStep: (index: number) => void;
}

const OnboardingContext = createContext<OnboardingContextValue | null>(null);

export function useOnboarding() {
  const context = useContext(OnboardingContext);
  if (context === null) {
    throw new Error("useOnboarding must be used within an OnboardingProvider");
  }
  return context;
}

export function OnboardingProvider({ children }: { children: ReactNode }) {
  const [currentStepIndex, setCurrentStepIndex] = useState(0);

  const goToNext = useCallback(() => {
    setCurrentStepIndex((prev) => {
      if (prev < ONBOARDING_STEPS.length - 1) {
        return prev + 1;
      }
      return prev;
    });
  }, []);

  const goToPrevious = useCallback(() => {
    setCurrentStepIndex((prev) => {
      if (prev > 0) {
        return prev - 1;
      }
      return prev;
    });
  }, []);

  const goToStep = useCallback((index: number) => {
    if (index >= 0 && index < ONBOARDING_STEPS.length) {
      setCurrentStepIndex(index);
    }
  }, []);

  const currentStep = ONBOARDING_STEPS[currentStepIndex];

  return (
    <OnboardingContext.Provider
      value={{
        currentStepIndex,
        currentStep,
        steps: ONBOARDING_STEPS,
        goToNext,
        goToPrevious,
        goToStep,
      }}
    >
      {children}
    </OnboardingContext.Provider>
  );
}
