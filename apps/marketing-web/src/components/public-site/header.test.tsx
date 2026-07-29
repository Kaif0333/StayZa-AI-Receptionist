import {
  act,
  fireEvent,
  render,
  screen,
  waitFor,
  within,
} from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { describe, expect, it, vi } from "vitest";

import { isCurrentPath, isExactCurrentPath, PublicHeader } from "./header";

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
  it("maps supporting pages to an intentional primary navigation group", () => {
    expect(isCurrentPath("/features", "/product")).toBe(true);
    expect(isCurrentPath("/demo", "/product")).toBe(true);
    expect(isCurrentPath("/pilot", "/pricing")).toBe(true);
    expect(isCurrentPath("/security", "/resources")).toBe(true);
    expect(isCurrentPath("/company", "/company")).toBe(true);
    expect(isCurrentPath("/founding-hotels", "/company")).toBe(true);
    expect(isCurrentPath("/contact", "/company")).toBe(true);
    expect(isCurrentPath("/solutions/hotels", "/solutions")).toBe(true);
    expect(isCurrentPath("/pricing", "/product")).toBe(false);
  });

  it("reserves aria-current semantics for the actual link destination", () => {
    expect(isExactCurrentPath("/company", "/company")).toBe(true);
    expect(isExactCurrentPath("/company/", "/company")).toBe(true);
    expect(isExactCurrentPath("/founding-hotels", "/company")).toBe(false);
    expect(isExactCurrentPath("/solutions/hotels", "/solutions")).toBe(false);
  });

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
    const mobileNavigation = screen.getByRole("navigation", {
      hidden: true,
      name: "Mobile navigation",
    });
    const mobileMenu = mobileNavigation.parentElement;

    expect(mobileMenu).toHaveAttribute("aria-hidden", "true");
    expect(mobileMenu).toHaveAttribute("inert");

    await user.click(trigger);
    expect(mobileMenu).toHaveAttribute("aria-hidden", "false");
    expect(mobileMenu).not.toHaveAttribute("inert");
    expect(
      within(mobileNavigation).getByRole("link", {
        name: "Existing hotel sign-in",
      }),
    ).toHaveAttribute("href", "/login");

    await user.keyboard("{Escape}");
    expect(mobileMenu).toHaveAttribute("aria-hidden", "true");
    expect(mobileMenu).toHaveAttribute("inert");
    expect(trigger).toHaveFocus();
  });

  it("restores focus to the brand when an open compact menu crosses the desktop breakpoint", async () => {
    const desktopListeners = new Set<EventListener>();
    const addEventListener = vi.fn(
      (_type: string, listener: EventListenerOrEventListenerObject) => {
        if (typeof listener === "function") {
          desktopListeners.add(listener);
        }
      },
    );
    const removeEventListener = vi.fn(
      (_type: string, listener: EventListenerOrEventListenerObject) => {
        if (typeof listener === "function") {
          desktopListeners.delete(listener);
        }
      },
    );
    const mediaQuery = {
      matches: false,
      media: "(min-width: 62.001rem)",
      onchange: null,
      addEventListener,
      removeEventListener,
      addListener: vi.fn(),
      removeListener: vi.fn(),
      dispatchEvent: vi.fn(() => true),
    } as unknown as MediaQueryList;
    const originalMatchMedia = window.matchMedia;
    Object.defineProperty(window, "matchMedia", {
      configurable: true,
      value: vi.fn(() => mediaQuery),
    });

    try {
      const user = userEvent.setup();
      const { unmount } = render(<PublicHeader />);
      const trigger = screen.getByRole("button", {
        name: "Open navigation",
      });
      const mobileNavigation = screen.getByRole("navigation", {
        hidden: true,
        name: "Mobile navigation",
      });
      const mobileMenu = mobileNavigation.parentElement;

      await user.click(trigger);
      const productLink = within(mobileNavigation).getByRole("link", {
        name: "Product",
      });
      productLink.focus();
      expect(productLink).toHaveFocus();

      const desktopEvent = Object.assign(new Event("change"), {
        matches: true,
        media: mediaQuery.media,
      }) as MediaQueryListEvent;
      act(() => {
        desktopListeners.forEach((listener) => listener(desktopEvent));
      });

      expect(mobileMenu).toHaveAttribute("aria-hidden", "true");
      expect(mobileMenu).toHaveAttribute("inert");
      await waitFor(() =>
        expect(screen.getByRole("link", { name: "StayZa home" })).toHaveFocus(),
      );

      const removeCallsBeforeUnmount = removeEventListener.mock.calls.length;
      unmount();
      expect(removeEventListener).toHaveBeenCalledTimes(
        removeCallsBeforeUnmount + 1,
      );
    } finally {
      Object.defineProperty(window, "matchMedia", {
        configurable: true,
        value: originalMatchMedia,
      });
    }
  });

  it("strengthens the sticky surface after the page begins scrolling", async () => {
    Object.defineProperty(window, "scrollY", {
      configurable: true,
      value: 24,
    });

    render(<PublicHeader />);
    fireEvent.scroll(window);

    await waitFor(() =>
      expect(screen.getByRole("banner")).toHaveAttribute(
        "data-scrolled",
        "true",
      ),
    );

    Object.defineProperty(window, "scrollY", {
      configurable: true,
      value: 0,
    });
  });
});
