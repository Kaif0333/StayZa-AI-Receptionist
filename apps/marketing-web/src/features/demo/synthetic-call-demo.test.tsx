import { render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { describe, expect, it } from "vitest";

import { SyntheticCallDemo } from "./synthetic-call-demo";

describe("SyntheticCallDemo", () => {
  it("discloses that the experience has no live provider or booking", () => {
    render(<SyntheticCallDemo />);

    expect(screen.getByText("Synthetic demonstration only")).toBeVisible();
    expect(
      screen.getByText(/No live call, provider, WhatsApp message, payment/i),
    ).toBeVisible();
  });

  it("lets a keyboard user step through the deterministic scenario", async () => {
    const user = userEvent.setup();
    render(<SyntheticCallDemo />);

    await user.click(screen.getByRole("button", { name: "Start demo" }));
    expect(screen.getByText("Step 1 of 8")).toBeVisible();
    expect(screen.getByText(/Do you have one Deluxe Room/i)).toBeVisible();

    await user.click(screen.getByRole("button", { name: "Next step" }));
    expect(screen.getByText("Step 2 of 8")).toBeVisible();
    expect(
      screen.getByText(/I will check the sample property system/i),
    ).toBeVisible();
  });

  it("can restart without preserving a completed state", async () => {
    const user = userEvent.setup();
    render(<SyntheticCallDemo />);

    await user.click(screen.getByRole("button", { name: "Start demo" }));
    await user.click(screen.getByRole("button", { name: "Next step" }));
    await user.click(screen.getByRole("button", { name: "Restart" }));

    expect(screen.getByText("Step 1 of 8")).toBeVisible();
    expect(
      screen.queryByText(/I will check the sample property system/i),
    ).not.toBeInTheDocument();
  });
});
