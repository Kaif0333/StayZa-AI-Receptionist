import { render, screen, within } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { describe, expect, it, vi } from "vitest";

import { PublicHeader } from "./header";

vi.mock("next/image", () => ({
  default: ({ alt }: { alt: string }) => <span aria-label={alt || undefined} />,
}));

vi.mock("next/navigation", () => ({
  usePathname: () => "/",
}));

vi.mock("@stayza/brand", () => ({ appIcon: "/stayza-icon.png" }));

vi.mock("@stayza/ui/theme/selector", () => ({
  ThemeSelector: () => <div aria-label="Theme selector" />,
}));

describe("PublicHeader", () => {
  it("keeps existing-customer sign in and the demo action visible on desktop", () => {
    render(<PublicHeader />);

    expect(
      screen.getByRole("link", { name: "Existing customer sign in" }),
    ).toHaveAttribute("href", "/login");
    expect(screen.getByRole("link", { name: "Explore demo" })).toHaveAttribute(
      "href",
      "/demo",
    );
  });

  it("opens, closes, and restores focus for the keyboard mobile-menu path", async () => {
    const user = userEvent.setup();
    render(<PublicHeader />);

    const trigger = screen.getByRole("button", { name: "Open navigation" });
    expect(
      screen.getByRole("navigation", {
        hidden: true,
        name: "Mobile navigation",
      }),
    ).not.toBeVisible();

    await user.click(trigger);
    const mobileNavigation = screen.getByRole("navigation", {
      name: "Mobile navigation",
    });
    expect(mobileNavigation).toBeVisible();
    expect(
      within(mobileNavigation).getByRole("link", {
        name: "Existing hotel sign-in",
      }),
    ).toHaveAttribute("href", "/login");

    await user.keyboard("{Escape}");
    expect(mobileNavigation).not.toBeVisible();
    expect(trigger).toHaveFocus();
  });
});
