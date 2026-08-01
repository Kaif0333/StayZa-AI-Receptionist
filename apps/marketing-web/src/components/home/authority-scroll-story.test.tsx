import { render, screen } from "@testing-library/react";
import { describe, expect, it } from "vitest";

import { workflowSteps } from "../../content/site-content";
import { AuthorityScrollStory } from "./authority-scroll-story";

describe("AuthorityScrollStory", () => {
  it("preserves the ordered workflow and marks each reading card for bounded depth", () => {
    const { container } = render(
      <AuthorityScrollStory steps={workflowSteps.slice(0, 2)} />,
    );

    expect(
      screen.getByRole("list", { name: /intended StayZa enquiry/i }),
    ).toBeVisible();
    expect(screen.getAllByRole("listitem")).toHaveLength(5);
    expect(
      screen.getByRole("heading", { name: "A guest starts an enquiry" }),
    ).toBeVisible();

    const steps = container.querySelectorAll(
      ".marketing-home-authority-story__step",
    );
    expect(steps).toHaveLength(2);
    steps.forEach((step) => {
      expect(step).toHaveAttribute("data-spatial-scroll", "authority-card");
    });
  });
});
