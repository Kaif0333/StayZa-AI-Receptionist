"use client";

import React from "react";

import { useOnboarding } from "../onboarding-provider";

export function Stepper() {
  const { steps, currentStepIndex } = useOnboarding();

  return (
    <nav aria-label="Onboarding steps" className="mb-6">
      <ol className="flex flex-wrap items-center gap-4 border-b border-[var(--border)] pb-4">
        {steps.map((step, index) => {
          const isActive = index === currentStepIndex;
          const isCompleted = index < currentStepIndex;

          return (
            <li
              key={step.code}
              className="flex items-center gap-2 whitespace-nowrap"
              style={{
                opacity: isActive || isCompleted ? 1 : 0.5,
              }}
            >
              <div
                className="flex h-7 w-7 items-center justify-center rounded-full text-xs font-medium"
                style={{
                  background: isActive
                    ? "var(--primary)"
                    : isCompleted
                      ? "var(--success)"
                      : "var(--border)",
                  color:
                    isActive || isCompleted
                      ? "var(--surface)"
                      : "var(--text-muted)",
                }}
              >
                {isCompleted ? "✓" : index + 1}
              </div>
              <span
                style={{
                  fontWeight: isActive ? 600 : 400,
                  color: isActive ? "var(--primary)" : "var(--text-secondary)",
                }}
              >
                {step.label}
              </span>
              {index < steps.length - 1 && (
                <span className="ml-2 text-[var(--border-strong)]" aria-hidden="true">
                  →
                </span>
              )}
            </li>
          );
        })}
      </ol>
    </nav>
  );
}
