"use client";

import React from "react";

import { useOnboarding } from "../onboarding-provider";

export function NavigationButtons() {
  const { currentStepIndex, steps, goToNext, goToPrevious } = useOnboarding();

  const isFirstStep = currentStepIndex === 0;
  const isLastStep = currentStepIndex === steps.length - 1;

  const handleSaveAndContinueLater = () => {
    // TODO: Implement "Save & Continue Later" in a future milestone.
  };

  return (
    <div className="mt-8 flex items-center justify-between border-t border-[var(--border)] pt-6">
      <div>
        <button
          className="stayza-secondary-button"
          disabled={isFirstStep}
          onClick={goToPrevious}
          type="button"
        >
          Previous
        </button>
      </div>
      <div className="flex gap-4">
        <button
          className="stayza-secondary-button"
          onClick={handleSaveAndContinueLater}
          type="button"
        >
          Save & Continue Later
        </button>
        <button
          className="stayza-primary-button"
          disabled={isLastStep}
          onClick={goToNext}
          type="button"
        >
          {isLastStep ? "Submit" : "Next"}
        </button>
      </div>
    </div>
  );
}
