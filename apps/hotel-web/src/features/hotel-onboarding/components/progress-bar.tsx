"use client";

import React from "react";

import { useOnboarding } from "../onboarding-provider";

export function ProgressBar() {
  const { currentStepIndex, steps } = useOnboarding();
  const percentage = Math.round(((currentStepIndex + 1) / steps.length) * 100);

  return (
    <div className="mb-6">
      <div className="mb-2 flex justify-between text-sm text-[var(--text-secondary)]">
        <span>Onboarding Progress</span>
        <span>
          {percentage}% Complete (Step {currentStepIndex + 1} of {steps.length})
        </span>
      </div>
      <div className="h-2 w-full overflow-hidden rounded-full bg-[var(--border)]">
        <div
          className="h-full bg-[var(--primary)] transition-all duration-300 ease-out"
          style={{ width: `${percentage}%` }}
        />
      </div>
    </div>
  );
}
