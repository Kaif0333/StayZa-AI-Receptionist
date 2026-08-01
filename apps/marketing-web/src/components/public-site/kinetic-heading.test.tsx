import { render, screen } from "@testing-library/react";
import { describe, expect, it } from "vitest";

import { KineticHeading } from "./kinetic-heading";

describe("KineticHeading", () => {
  it("keeps one accessible heading while exposing finite word-reveal hooks", () => {
    const { container } = render(
      <KineticHeading
        lines={[
          { text: "Answer Every Call." },
          { accent: true, text: "Capture Every Opportunity." },
        ]}
      />,
    );

    const heading = screen.getByRole("heading", {
      name: "Answer Every Call. Capture Every Opportunity.",
    });
    expect(heading).toBeVisible();
    expect(heading.textContent).toBe(
      "Answer Every Call. Capture Every Opportunity.",
    );

    const words = container.querySelectorAll(".marketing-kinetic-word");
    expect(words).toHaveLength(6);
    expect(words[0]).toHaveStyle("--marketing-word-index: 0");
    expect(words[5]).toHaveStyle("--marketing-word-index: 5");
    expect(
      container.querySelector('.marketing-kinetic-line[data-accent="true"]'),
    ).toHaveTextContent("Capture Every Opportunity.");
  });
});
