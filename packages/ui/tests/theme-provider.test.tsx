import "@testing-library/jest-dom/vitest";

import { cleanup, render, screen, waitFor } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";

import { AppShell } from "../src/shell/app-shell";
import { ThemePreview } from "../src/theme/theme-preview";
import { ThemeProvider } from "../src/theme/theme-provider";
import { ThemeSelector } from "../src/theme/theme-selector";

function setMediaPreferences({
  dark = false,
  reducedMotion = false,
}: {
  dark?: boolean;
  reducedMotion?: boolean;
}) {
  vi.stubGlobal(
    "matchMedia",
    vi.fn((query: string) => ({
      matches:
        (query.includes("prefers-color-scheme: dark") && dark) ||
        (query.includes("prefers-reduced-motion: reduce") && reducedMotion),
      media: query,
      onchange: null,
      addEventListener: vi.fn(),
      removeEventListener: vi.fn(),
      addListener: vi.fn(),
      removeListener: vi.fn(),
      dispatchEvent: vi.fn(),
    })),
  );
}

beforeEach(() => {
  localStorage.clear();
  delete document.documentElement.dataset.theme;
  setMediaPreferences({});
});

afterEach(() => {
  cleanup();
  vi.unstubAllGlobals();
});

describe("ThemeProvider", () => {
  it("uses the dark system preference when no theme is stored", async () => {
    setMediaPreferences({ dark: true });
    render(
      <ThemeProvider>
        <ThemeSelector />
      </ThemeProvider>,
    );

    await waitFor(() => {
      expect(document.documentElement.dataset.theme).toBe("midnight-stay-dark");
    });
  });

  it("prefers a valid stored theme over the system preference", async () => {
    localStorage.setItem("stayza-theme", "warm-horizon-sunset");
    setMediaPreferences({ dark: true });
    render(
      <ThemeProvider>
        <ThemeSelector />
      </ThemeProvider>,
    );

    await waitFor(() => {
      expect(document.documentElement.dataset.theme).toBe(
        "warm-horizon-sunset",
      );
    });
  });

  it("sets and persists Cloud Light without reloading", async () => {
    localStorage.setItem("stayza-theme", "warm-horizon-sunset");
    const user = userEvent.setup();
    render(
      <ThemeProvider>
        <ThemeSelector />
      </ThemeProvider>,
    );

    await user.click(await screen.findByRole("radio", { name: "Light" }));
    expect(document.documentElement.dataset.theme).toBe("cloud-light");
    expect(localStorage.getItem("stayza-theme")).toBe("cloud-light");
  });

  it("renders named controls with an icon and visible text", () => {
    render(
      <ThemeProvider>
        <ThemeSelector />
      </ThemeProvider>,
    );

    for (const label of ["Light", "Sunset", "Dark"]) {
      const button = screen.getByRole("radio", { name: label });
      expect(button.tagName).toBe("BUTTON");
      expect(button).toHaveTextContent(label);
      expect(button.querySelector("svg")).toBeInTheDocument();
    }
  });

  it("supports keyboard navigation and selection", async () => {
    const user = userEvent.setup();
    render(
      <ThemeProvider>
        <ThemeSelector />
      </ThemeProvider>,
    );

    await user.tab();
    expect(screen.getByRole("radio", { name: "Light" })).toHaveFocus();
    await user.keyboard("{ArrowRight}{Enter}");
    expect(screen.getByRole("radio", { name: "Sunset" })).toHaveFocus();
    expect(document.documentElement.dataset.theme).toBe("warm-horizon-sunset");
  });

  it("keeps visible selected-state feedback with reduced motion", async () => {
    setMediaPreferences({ reducedMotion: true });
    const user = userEvent.setup();
    render(
      <ThemeProvider>
        <ThemeSelector />
      </ThemeProvider>,
    );

    const dark = screen.getByRole("radio", { name: "Dark" });
    await user.click(dark);
    expect(dark).toHaveAttribute("data-state", "on");
    expect(dark).toHaveTextContent("Dark");
  });
});

describe("AppShell", () => {
  it("renders one banner, one main landmark, and a synthetic-data badge", () => {
    render(
      <ThemeProvider>
        <AppShell
          productName="StayZa Hotel"
          eyebrow="Hotel workspace preview"
          title="A calm front desk for every shift."
          description="Synthetic Milestone 0 shell."
        />
      </ThemeProvider>,
    );

    expect(screen.getAllByRole("banner")).toHaveLength(1);
    expect(screen.getAllByRole("main")).toHaveLength(1);
    expect(screen.getByText("Synthetic demo data")).toBeVisible();
  });

  it("renders preview theme controls and the synthetic-data boundary", () => {
    render(
      <ThemeProvider>
        <ThemePreview />
      </ThemeProvider>,
    );

    expect(screen.getByText("Synthetic demo data")).toBeVisible();
    expect(
      screen.getByRole("radiogroup", { name: "Appearance" }),
    ).toBeVisible();
    for (const label of ["Light", "Sunset", "Dark"]) {
      expect(screen.getByRole("radio", { name: label })).toBeVisible();
    }
  });
});
