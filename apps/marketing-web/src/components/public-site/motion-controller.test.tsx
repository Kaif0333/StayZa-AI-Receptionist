import { render, screen, waitFor } from "@testing-library/react";
import { afterEach, describe, expect, it, vi } from "vitest";

import { MarketingMotionController } from "./motion-controller";

const navigation = vi.hoisted(() => ({ pathname: "/" }));

vi.mock("next/navigation", () => ({
  usePathname: () => navigation.pathname,
}));

function createMediaQueryList(matches: boolean) {
  const addEventListener = vi.fn();
  const removeEventListener = vi.fn();

  return {
    addEventListener,
    list: {
      matches,
      media: "(prefers-reduced-motion: reduce)",
      onchange: null,
      addEventListener,
      removeEventListener,
      addListener: vi.fn(),
      removeListener: vi.fn(),
      dispatchEvent: vi.fn(() => true),
    } as MediaQueryList,
    removeEventListener,
  };
}

function motionFixture() {
  return (
    <div className="marketing-site" data-testid="site">
      <div data-motion="surface" data-testid="surface" />
      <div data-motion-loop data-testid="ambient" />
      <MarketingMotionController />
    </div>
  );
}

afterEach(() => {
  navigation.pathname = "/";
  vi.restoreAllMocks();
  vi.unstubAllGlobals();
  delete document.documentElement.dataset.motionReady;
});

describe("MarketingMotionController", () => {
  it("keeps content visible and disables ambient loops for reduced motion", async () => {
    const media = createMediaQueryList(true);
    vi.stubGlobal(
      "matchMedia",
      vi.fn(() => media.list),
    );

    render(motionFixture());

    await waitFor(() =>
      expect(screen.getByTestId("surface")).toHaveAttribute(
        "data-motion-visible",
        "true",
      ),
    );
    expect(screen.getByTestId("ambient")).toHaveAttribute(
      "data-motion-active",
      "false",
    );
    expect(document.documentElement).toHaveAttribute(
      "data-motion-ready",
      "true",
    );
    expect(screen.getByTestId("site")).toHaveAttribute("data-route", "/");
  });

  it("reveals finite surfaces once, keeps loops observed, and cleans up route state", async () => {
    const media = createMediaQueryList(false);
    vi.stubGlobal(
      "matchMedia",
      vi.fn(() => media.list),
    );

    const observers: MockIntersectionObserver[] = [];

    class MockIntersectionObserver implements IntersectionObserver {
      readonly root = null;
      readonly rootMargin: string;
      readonly scrollMargin = "0px";
      readonly thresholds: readonly number[];
      readonly observe = vi.fn();
      readonly unobserve = vi.fn();
      readonly disconnect = vi.fn();
      readonly takeRecords = vi.fn(() => []);

      constructor(
        private readonly callback: IntersectionObserverCallback,
        options: IntersectionObserverInit = {},
      ) {
        this.rootMargin = options.rootMargin ?? "0px";
        this.thresholds = Array.isArray(options.threshold)
          ? options.threshold
          : [options.threshold ?? 0];
        observers.push(this);
      }

      trigger(target: Element, isIntersecting: boolean) {
        const rect = target.getBoundingClientRect();
        this.callback(
          [
            {
              boundingClientRect: rect,
              intersectionRatio: isIntersecting ? 1 : 0,
              intersectionRect: isIntersecting ? rect : new DOMRect(),
              isIntersecting,
              rootBounds: null,
              target,
              time: performance.now(),
            },
          ],
          this,
        );
      }
    }

    vi.stubGlobal("IntersectionObserver", MockIntersectionObserver);
    vi.spyOn(HTMLElement.prototype, "getBoundingClientRect").mockReturnValue(
      new DOMRect(0, 2000, 100, 100),
    );

    const { rerender, unmount } = render(
      <div className="marketing-site" data-testid="site">
        <div data-motion="surface" data-testid="finite" />
        <div data-motion="surface" data-motion-loop data-testid="loop" />
        <MarketingMotionController />
      </div>,
    );

    const site = screen.getByTestId("site");
    const finite = screen.getByTestId("finite");
    const loop = screen.getByTestId("loop");

    expect(site).toHaveAttribute("data-route", "/");
    expect(document.documentElement).toHaveAttribute(
      "data-motion-ready",
      "true",
    );
    expect(finite).not.toHaveAttribute("data-motion-visible");
    expect(loop).not.toHaveAttribute("data-motion-visible");
    expect(observers).toHaveLength(1);
    expect(observers[0]?.observe).toHaveBeenCalledTimes(2);

    observers[0]?.trigger(finite, true);
    expect(finite).toHaveAttribute("data-motion-visible", "true");
    expect(observers[0]?.unobserve).toHaveBeenCalledWith(finite);

    observers[0]?.trigger(loop, true);
    expect(loop).toHaveAttribute("data-motion-visible", "true");
    expect(loop).toHaveAttribute("data-motion-active", "true");
    expect(observers[0]?.unobserve).not.toHaveBeenCalledWith(loop);

    observers[0]?.trigger(loop, false);
    expect(loop).toHaveAttribute("data-motion-active", "false");

    navigation.pathname = "/product";
    rerender(
      <div className="marketing-site" data-testid="site">
        <div data-motion="surface" data-testid="finite" />
        <div data-motion="surface" data-motion-loop data-testid="loop" />
        <MarketingMotionController />
      </div>,
    );

    expect(observers[0]?.disconnect).toHaveBeenCalledTimes(1);
    expect(media.removeEventListener).toHaveBeenCalledTimes(1);
    expect(site).toHaveAttribute("data-route", "/product");
    expect(observers).toHaveLength(2);

    unmount();

    expect(observers[1]?.disconnect).toHaveBeenCalledTimes(1);
    expect(media.removeEventListener).toHaveBeenCalledTimes(2);
    expect(document.documentElement).not.toHaveAttribute("data-motion-ready");
    expect(site).not.toHaveAttribute("data-route");
  });
});
