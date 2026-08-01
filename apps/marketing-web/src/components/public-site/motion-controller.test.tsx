import {
  cleanup,
  fireEvent,
  render,
  screen,
  waitFor,
} from "@testing-library/react";
import { afterEach, describe, expect, it, vi } from "vitest";

import { MarketingMotionController } from "./motion-controller";

const navigation = vi.hoisted(() => ({ pathname: "/" }));
const originalConnection = Object.getOwnPropertyDescriptor(
  navigator,
  "connection",
);

vi.mock("next/navigation", () => ({
  usePathname: () => navigation.pathname,
}));

type MutableMediaQuery = {
  list: MediaQueryList;
  setMatches: (matches: boolean) => void;
};

function createMediaQueryList(
  query: string,
  initialMatches: boolean,
): MutableMediaQuery {
  let matches = initialMatches;
  const modernListeners = new Set<(event: MediaQueryListEvent) => void>();
  const legacyListeners = new Set<(event: MediaQueryListEvent) => void>();

  const list = {
    get matches() {
      return matches;
    },
    media: query,
    onchange: null,
    addEventListener: vi.fn(
      (_type: string, listener: (event: MediaQueryListEvent) => void) => {
        modernListeners.add(listener);
      },
    ),
    removeEventListener: vi.fn(
      (_type: string, listener: (event: MediaQueryListEvent) => void) => {
        modernListeners.delete(listener);
      },
    ),
    addListener: vi.fn((listener: (event: MediaQueryListEvent) => void) => {
      legacyListeners.add(listener);
    }),
    removeListener: vi.fn((listener: (event: MediaQueryListEvent) => void) => {
      legacyListeners.delete(listener);
    }),
    dispatchEvent: vi.fn(() => true),
  } as unknown as MediaQueryList;

  return {
    list,
    setMatches(nextMatches) {
      matches = nextMatches;
      const event = { matches, media: query } as MediaQueryListEvent;
      modernListeners.forEach((listener) => listener(event));
      legacyListeners.forEach((listener) => listener(event));
    },
  };
}

function installMatchMedia(states: Record<string, boolean> = {}) {
  const queries = new Map<string, MutableMediaQuery>();
  const matchMedia = vi.fn((query: string) => {
    let media = queries.get(query);
    if (!media) {
      media = createMediaQueryList(query, states[query] ?? false);
      queries.set(query, media);
    }
    return media.list;
  });

  vi.stubGlobal("matchMedia", matchMedia);

  return {
    get(query: string) {
      return queries.get(query);
    },
    matchMedia,
  };
}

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

function installIntersectionObserver() {
  const observers: MockIntersectionObserver[] = [];

  vi.stubGlobal(
    "IntersectionObserver",
    class extends MockIntersectionObserver {
      constructor(
        callback: IntersectionObserverCallback,
        options: IntersectionObserverInit = {},
      ) {
        super(callback, options);
        observers.push(this);
      }
    },
  );

  return observers;
}

function installAnimationFrame() {
  let nextFrame = 0;
  const frames = new Map<number, FrameRequestCallback>();
  const request = vi.fn((callback: FrameRequestCallback) => {
    nextFrame += 1;
    frames.set(nextFrame, callback);
    return nextFrame;
  });
  const cancel = vi.fn((frame: number) => {
    frames.delete(frame);
  });

  vi.stubGlobal("requestAnimationFrame", request);
  vi.stubGlobal("cancelAnimationFrame", cancel);

  return {
    cancel,
    flush() {
      const pending = Array.from(frames.entries());
      frames.clear();
      pending.forEach(([, callback]) => callback(performance.now()));
    },
    request,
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
  cleanup();
  navigation.pathname = "/";
  vi.restoreAllMocks();
  vi.unstubAllGlobals();
  delete document.documentElement.dataset.motionReady;

  if (originalConnection) {
    Object.defineProperty(navigator, "connection", originalConnection);
  } else {
    Reflect.deleteProperty(navigator, "connection");
  }
});

describe("MarketingMotionController", () => {
  it("keeps content visible, disables ambient loops, and uses the reduced profile", async () => {
    installMatchMedia({ "(prefers-reduced-motion: reduce)": true });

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
    expect(screen.getByTestId("site")).toHaveAttribute(
      "data-motion-profile",
      "reduced",
    );
  });

  it("reveals finite surfaces once, keeps loops observed, and cleans up route state", () => {
    const media = installMatchMedia();
    const observers = installIntersectionObserver();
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
    expect(site).toHaveAttribute("data-motion-profile", "full");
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
    expect(
      media.get("(prefers-reduced-motion: reduce)")?.list.removeEventListener,
    ).toHaveBeenCalledTimes(1);
    expect(site).toHaveAttribute("data-route", "/product");
    expect(site).toHaveAttribute("data-motion-profile", "full");
    expect(observers).toHaveLength(2);

    unmount();

    expect(observers[1]?.disconnect).toHaveBeenCalledTimes(1);
    expect(
      media.get("(prefers-reduced-motion: reduce)")?.list.removeEventListener,
    ).toHaveBeenCalledTimes(2);
    expect(document.documentElement).not.toHaveAttribute("data-motion-ready");
    expect(site).not.toHaveAttribute("data-route");
    expect(site).not.toHaveAttribute("data-motion-profile");
  });

  it.each([
    ["slow display updates", "(update: slow)"],
    ["a coarse pointer", "(pointer: coarse)"],
    ["no hover support", "(hover: none)"],
  ])("uses the lite profile and gates pointer work for %s", (_name, query) => {
    installMatchMedia({ [query]: true });
    const observers = installIntersectionObserver();
    const animationFrame = installAnimationFrame();

    render(
      <div className="marketing-site" data-testid="site">
        <div data-motion-loop data-testid="ambient" />
        <div data-pointer-field data-testid="pointer-field">
          <button data-magnetic type="button" data-testid="magnetic">
            Explore
          </button>
        </div>
        <MarketingMotionController />
      </div>,
    );

    fireEvent.pointerMove(screen.getByTestId("magnetic"), {
      clientX: 50,
      clientY: 50,
    });

    expect(screen.getByTestId("site")).toHaveAttribute(
      "data-motion-profile",
      "lite",
    );
    observers[0]?.trigger(screen.getByTestId("ambient"), true);
    expect(screen.getByTestId("ambient")).toHaveAttribute(
      "data-motion-active",
      "false",
    );
    expect(animationFrame.request).not.toHaveBeenCalled();
  });

  it("uses the lite profile and gates pointer work when data saver is enabled", () => {
    installMatchMedia();
    const animationFrame = installAnimationFrame();
    Object.defineProperty(navigator, "connection", {
      configurable: true,
      value: { saveData: true },
    });

    render(
      <div className="marketing-site" data-testid="site">
        <div data-pointer-field data-testid="pointer-field" />
        <MarketingMotionController />
      </div>,
    );

    fireEvent.pointerMove(screen.getByTestId("pointer-field"), {
      clientX: 50,
      clientY: 50,
    });

    expect(screen.getByTestId("site")).toHaveAttribute(
      "data-motion-profile",
      "lite",
    );
    expect(animationFrame.request).not.toHaveBeenCalled();
  });

  it("runs pointer-field and magnetic updates through one delegated animation frame", () => {
    installMatchMedia();
    installIntersectionObserver();
    const animationFrame = installAnimationFrame();

    render(
      <div className="marketing-site" data-testid="site">
        <div data-pointer-field data-testid="pointer-field">
          <button data-magnetic type="button" data-testid="magnetic">
            <span data-testid="magnetic-label">Explore</span>
          </button>
        </div>
        <MarketingMotionController />
      </div>,
    );

    const field = screen.getByTestId("pointer-field");
    const magnetic = screen.getByTestId("magnetic");
    const label = screen.getByTestId("magnetic-label");

    vi.spyOn(HTMLElement.prototype, "getBoundingClientRect").mockImplementation(
      function mockRect(this: HTMLElement) {
        if (this === field) {
          return new DOMRect(0, 0, 200, 100);
        }
        if (this === magnetic) {
          return new DOMRect(50, 25, 100, 50);
        }
        return new DOMRect();
      },
    );

    fireEvent.pointerMove(label, { clientX: 125, clientY: 60 });

    expect(animationFrame.request).toHaveBeenCalledTimes(1);
    expect(field.style.getPropertyValue("--pointer-x")).toBe("");
    expect(magnetic.style.getPropertyValue("--magnetic-x")).toBe("");

    animationFrame.flush();

    expect(field.style.getPropertyValue("--pointer-x")).toBe("62.5%");
    expect(field.style.getPropertyValue("--pointer-y")).toBe("60%");
    expect(field.style.getPropertyValue("--pointer-progress-x")).toBe("0.25");
    expect(field.style.getPropertyValue("--pointer-progress-y")).toBe("0.2");
    expect(field.style.getPropertyValue("--pointer-shift-x")).toBe("2px");
    expect(field.style.getPropertyValue("--pointer-shift-y")).toBe("1.6px");
    expect(magnetic.style.getPropertyValue("--magnetic-x")).toBe("3.5px");
    expect(magnetic.style.getPropertyValue("--magnetic-y")).toBe("1.4px");

    fireEvent.pointerLeave(screen.getByTestId("site"));

    expect(field.style.getPropertyValue("--pointer-x")).toBe("");
    expect(magnetic.style.getPropertyValue("--magnetic-x")).toBe("");
  });

  it("pauses visible loops and pointer work while the document is hidden", () => {
    installMatchMedia();
    const observers = installIntersectionObserver();
    const animationFrame = installAnimationFrame();
    let hidden = false;
    vi.spyOn(document, "hidden", "get").mockImplementation(() => hidden);
    vi.spyOn(HTMLElement.prototype, "getBoundingClientRect").mockReturnValue(
      new DOMRect(0, 2000, 100, 100),
    );

    render(
      <div className="marketing-site" data-testid="site">
        <div data-motion-loop data-testid="loop" />
        <div data-pointer-field data-testid="pointer-field" />
        <MarketingMotionController />
      </div>,
    );

    const loop = screen.getByTestId("loop");
    observers[0]?.trigger(loop, true);
    expect(loop).toHaveAttribute("data-motion-active", "true");

    hidden = true;
    document.dispatchEvent(new Event("visibilitychange"));

    expect(loop).toHaveAttribute("data-motion-active", "false");
    fireEvent.pointerMove(screen.getByTestId("pointer-field"), {
      clientX: 50,
      clientY: 50,
    });
    expect(animationFrame.request).not.toHaveBeenCalled();

    hidden = false;
    document.dispatchEvent(new Event("visibilitychange"));

    expect(loop).toHaveAttribute("data-motion-active", "true");
    expect(screen.getByTestId("site")).toHaveAttribute(
      "data-motion-profile",
      "full",
    );
  });

  it("restores controller-owned style variables and profile state on cleanup", () => {
    installMatchMedia();
    installIntersectionObserver();
    const animationFrame = installAnimationFrame();

    const { unmount } = render(
      <div
        className="marketing-site"
        data-testid="site"
        data-motion-profile="lite"
      >
        <div
          data-pointer-field
          data-testid="pointer-field"
          style={{ "--pointer-x": "12px" } as React.CSSProperties}
        />
        <MarketingMotionController />
      </div>,
    );

    const site = screen.getByTestId("site");
    const field = screen.getByTestId("pointer-field");
    vi.spyOn(field, "getBoundingClientRect").mockReturnValue(
      new DOMRect(0, 0, 100, 100),
    );

    fireEvent.pointerMove(field, { clientX: 75, clientY: 50 });
    animationFrame.flush();

    expect(site).toHaveAttribute("data-motion-profile", "full");
    expect(field.style.getPropertyValue("--pointer-x")).toBe("75%");

    unmount();

    expect(site).toHaveAttribute("data-motion-profile", "lite");
    expect(field.style.getPropertyValue("--pointer-x")).toBe("12px");
    expect(field.style.getPropertyValue("--pointer-y")).toBe("");
  });

  it("supports legacy matchMedia listener APIs and removes their listeners", () => {
    const addListener = vi.fn();
    const removeListener = vi.fn();
    vi.stubGlobal(
      "matchMedia",
      vi.fn(
        (query: string) =>
          ({
            matches: false,
            media: query,
            onchange: null,
            addListener,
            removeListener,
            dispatchEvent: vi.fn(() => true),
          }) as unknown as MediaQueryList,
      ),
    );
    vi.stubGlobal("IntersectionObserver", undefined);

    const { unmount } = render(motionFixture());

    expect(screen.getByTestId("site")).toHaveAttribute(
      "data-motion-profile",
      "full",
    );
    expect(addListener).toHaveBeenCalledTimes(4);

    unmount();

    expect(removeListener).toHaveBeenCalledTimes(4);
  });

  it("falls back safely when matchMedia and IntersectionObserver are unavailable", () => {
    vi.stubGlobal("matchMedia", undefined);
    vi.stubGlobal("IntersectionObserver", undefined);

    expect(() => render(motionFixture())).not.toThrow();

    expect(screen.getByTestId("site")).toHaveAttribute(
      "data-motion-profile",
      "full",
    );
    expect(screen.getByTestId("surface")).toHaveAttribute(
      "data-motion-visible",
      "true",
    );
    expect(screen.getByTestId("ambient")).toHaveAttribute(
      "data-motion-active",
      "false",
    );
  });
});
