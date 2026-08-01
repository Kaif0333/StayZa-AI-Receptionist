import { render, screen } from "@testing-library/react";
import { Bot, ShieldCheck } from "lucide-react";
import { describe, expect, it } from "vitest";

import { AuthorityNarrative } from "./authority-narrative";

describe("AuthorityNarrative", () => {
  it("keeps the ordered authority story semantic while marking only cards for spatial motion", () => {
    const { container } = render(
      <AuthorityNarrative
        id="authority-test"
        items={[
          {
            id: "conversation",
            step: 1,
            Icon: Bot,
            title: "AI communicates",
            description: "The assistant asks and clarifies.",
            authority: "Conversation layer",
            boundary: "It does not create hotel truth.",
          },
          {
            id: "verification",
            step: 2,
            Icon: ShieldCheck,
            title: "Verified systems decide",
            description: "Deterministic services validate the result.",
            authority: "Truth layer",
            boundary: "Only verified state can continue.",
          },
        ]}
      />,
    );

    expect(screen.getByRole("list")).toBeVisible();
    expect(screen.getAllByRole("listitem")).toHaveLength(2);
    expect(
      screen.getByRole("heading", { name: "AI communicates" }),
    ).toBeVisible();
    expect(screen.getByText("It does not create hotel truth.")).toBeVisible();

    const cards = container.querySelectorAll(
      ".marketing-authority-narrative__card",
    );
    expect(cards).toHaveLength(2);
    cards.forEach((card) => {
      expect(card).toHaveAttribute("data-spatial-scroll", "authority-card");
    });

    const rail = container.querySelector(
      ".marketing-authority-narrative__rail",
    );
    expect(rail).toHaveAttribute("aria-hidden", "true");
    expect(
      rail?.querySelectorAll("a, button, input, select, textarea"),
    ).toHaveLength(0);
  });
});
