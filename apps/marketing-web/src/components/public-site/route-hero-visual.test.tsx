import { render, screen } from "@testing-library/react";
import { afterEach, describe, expect, it, vi } from "vitest";

import {
  resolveRouteHeroVisualVariant,
  RouteHeroVisual,
  type RouteHeroVisualVariant,
} from "./route-hero-visual";

const navigation = vi.hoisted(() => ({ pathname: "/product" }));

vi.mock("next/navigation", () => ({
  usePathname: () => navigation.pathname,
}));

afterEach(() => {
  navigation.pathname = "/product";
});

describe("RouteHeroVisual", () => {
  it("infers a semantic product scene from the current route", () => {
    const { container } = render(<RouteHeroVisual />);

    const scene = screen.getByRole("img", {
      name: /synthetic front desk workspace/i,
    });
    expect(scene).toHaveAttribute("data-variant", "product");
    expect(scene).toHaveAttribute("data-layout", "workspace");
    expect(screen.getAllByText("Enquiry workspace")).toHaveLength(2);
    expect(screen.getByText("Staff review")).toBeInTheDocument();
    expect(container.querySelectorAll("[data-motion-loop]")).toHaveLength(1);
  });

  it.each([
    ["/solutions", "solutions"],
    ["/solutions/resorts", "solutions"],
    ["/solutions/service-apartments/", "solutions"],
    ["/how-it-works", "workflow"],
    ["/founding-hotels", "founding-hotels"],
    ["/get-started", "get-started"],
    ["/unknown-route", "generic"],
  ] satisfies readonly [string, RouteHeroVisualVariant][])(
    "maps %s to the %s visual",
    (pathname, expectedVariant) => {
      navigation.pathname = pathname;
      const { container } = render(<RouteHeroVisual />);

      expect(
        container.querySelector(".marketing-route-visual"),
      ).toHaveAttribute("data-variant", expectedVariant);
    },
  );

  it("lets an explicit variant override the current route", () => {
    navigation.pathname = "/pricing";
    const { container } = render(<RouteHeroVisual variant="security" />);

    expect(container.querySelector(".marketing-route-visual")).toHaveAttribute(
      "data-variant",
      "security",
    );
    expect(screen.getByText("Control stays explicit")).toBeInTheDocument();
  });

  it("supports every public-route variant with claim-safe interface copy", () => {
    const variants: readonly RouteHeroVisualVariant[] = [
      "product",
      "features",
      "solutions",
      "workflow",
      "pricing",
      "demo",
      "founding-hotels",
      "pilot",
      "security",
      "privacy",
      "terms",
      "resources",
      "faq",
      "help",
      "contact",
      "get-started",
      "generic",
    ];

    for (const variant of variants) {
      const { unmount } = render(<RouteHeroVisual variant={variant} />);
      const scene = screen.getByRole("img");

      expect(scene).toHaveAttribute("data-variant", variant);
      expect(scene).toHaveTextContent(
        /Synthetic interface · no live hotel, guest, inventory, payment, or booking data/i,
      );
      expect(scene).not.toHaveTextContent(
        /\b(guaranteed|certified|always accurate|confirmed booking|99\.?9?%)\b/i,
      );
      unmount();
    }
  });

  it("can be hidden from assistive technology when used decoratively", () => {
    const { container } = render(
      <RouteHeroVisual decorative variant="resources" />,
    );
    const scene = container.querySelector(".marketing-route-visual");

    expect(scene).toHaveAttribute("aria-hidden", "true");
    expect(scene).not.toHaveAttribute("role");
    expect(scene).not.toHaveAttribute("aria-label");
  });
});

describe("resolveRouteHeroVisualVariant", () => {
  it("normalises trailing slashes and safely falls back", () => {
    expect(resolveRouteHeroVisualVariant("/privacy/")).toBe("privacy");
    expect(resolveRouteHeroVisualVariant("/solutions/villas/")).toBe(
      "solutions",
    );
    expect(resolveRouteHeroVisualVariant(null)).toBe("generic");
  });
});
