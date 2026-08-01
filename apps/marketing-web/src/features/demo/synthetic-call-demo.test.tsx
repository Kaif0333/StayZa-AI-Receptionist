import { render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { describe, expect, it, vi } from "vitest";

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

  it("keeps playback running when Enter starts the demo", async () => {
    const originalMatchMedia = window.matchMedia;
    vi.stubGlobal(
      "matchMedia",
      vi.fn(
        (query: string) =>
          ({
            matches: false,
            media: query,
            onchange: null,
            addEventListener: vi.fn(),
            removeEventListener: vi.fn(),
            addListener: vi.fn(),
            removeListener: vi.fn(),
            dispatchEvent: vi.fn(() => true),
          }) as unknown as MediaQueryList,
      ),
    );
    const user = userEvent.setup();
    try {
      render(<SyntheticCallDemo />);

      const startButton = screen.getByRole("button", { name: "Start demo" });
      startButton.focus();
      await user.keyboard("{Enter}");

      expect(screen.getByText("Step 1 of 8")).toBeVisible();
      expect(screen.getByRole("button", { name: "Pause" })).toBeVisible();
      expect(screen.queryByRole("button", { name: "Resume" })).toBeNull();
    } finally {
      vi.stubGlobal("matchMedia", originalMatchMedia);
    }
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
