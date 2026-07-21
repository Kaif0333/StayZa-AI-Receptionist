"use client";

import React from "react";

import { FoundationState } from "@stayza/ui";

import { NavigationButtons } from "./components/navigation-buttons";
import { ProgressBar } from "./components/progress-bar";
import { Stepper } from "./components/stepper";
import { useOnboarding } from "./onboarding-provider";

interface StepPlaceholderProps {
  description: string;
  title: string;
}

function StepPlaceholder({ description, title }: StepPlaceholderProps) {
  return <FoundationState description={description} title={title} tone="empty" />;
}

export function HotelOnboarding() {
  const { currentStep, currentStepIndex } = useOnboarding();

  return (
    <>
      <header className="stayza-page-heading">
        <div>
          <h1>Hotel Onboarding</h1>
          <p>
            Configure your hotel details, rooms, and policies to get started on StayZa.
          </p>
        </div>
      </header>

      <section className="stayza-data-panel p-6" aria-label="Onboarding Wizard">
        <Stepper />
        <ProgressBar />

        <div className="min-h-[250px] my-6">
          {currentStepIndex === 0 ? (
            <StepPlaceholder
              description="The Property Details form will be implemented in the next milestone. This placeholder indicates where the configuration fields will be located."
              title="Property Details Form"
            />
          ) : (
            <StepPlaceholder
              description={`Placeholder for the ${currentStep.label} step. This screen will display onboarding configurations in the upcoming release milestones.`}
              title={currentStep.label}
            />
          )}
        </div>

        <NavigationButtons />
      </section>
    </>
  );
}
