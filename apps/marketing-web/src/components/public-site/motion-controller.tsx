"use client";

import { usePathname } from "next/navigation";
import { useEffect } from "react";

const motionSelector = "[data-motion], [data-motion-loop]";
const pointerFieldSelector = "[data-pointer-field]";
const magneticSelector = "[data-magnetic]";
const reducedMotionQuery = "(prefers-reduced-motion: reduce)";
const slowUpdateQuery = "(update: slow)";
const coarsePointerQuery = "(pointer: coarse)";
const noHoverQuery = "(hover: none)";

const pointerFieldVariables = [
  "--pointer-x",
  "--pointer-y",
  "--pointer-progress-x",
  "--pointer-progress-y",
  "--pointer-shift-x",
  "--pointer-shift-y",
] as const;
const magneticVariables = ["--magnetic-x", "--magnetic-y"] as const;

type MotionProfile = "full" | "lite" | "reduced";

type ConnectionLike = {
  saveData?: boolean;
  addEventListener?: (type: "change", listener: EventListener) => void;
  removeEventListener?: (type: "change", listener: EventListener) => void;
};

type NavigatorWithConnection = Navigator & {
  connection?: ConnectionLike;
};

type PendingPointer = {
  clientX: number;
  clientY: number;
  target: Element;
};

type ScheduledFrame = {
  id: number;
  usesTimeout: boolean;
};

function markVisible(element: HTMLElement) {
  if (element.hasAttribute("data-motion")) {
    element.dataset.motionVisible = "true";
  }
}

function safeMatchMedia(query: string) {
  if (typeof window.matchMedia !== "function") {
    return undefined;
  }

  try {
    return window.matchMedia(query);
  } catch {
    return undefined;
  }
}

function listenToMediaQuery(
  mediaQuery: MediaQueryList | undefined,
  listener: () => void,
) {
  if (!mediaQuery) {
    return () => undefined;
  }

  if (typeof mediaQuery.addEventListener === "function") {
    mediaQuery.addEventListener("change", listener);
    return () => {
      if (typeof mediaQuery.removeEventListener === "function") {
        mediaQuery.removeEventListener("change", listener);
      }
    };
  }

  if (typeof mediaQuery.addListener === "function") {
    mediaQuery.addListener(listener);
    return () => {
      if (typeof mediaQuery.removeListener === "function") {
        mediaQuery.removeListener(listener);
      }
    };
  }

  return () => undefined;
}

function resolveMotionProfile(
  reducedMotion: MediaQueryList | undefined,
  slowUpdate: MediaQueryList | undefined,
  coarsePointer: MediaQueryList | undefined,
  noHover: MediaQueryList | undefined,
  connection: ConnectionLike | undefined,
): MotionProfile {
  if (reducedMotion?.matches) {
    return "reduced";
  }

  if (
    slowUpdate?.matches ||
    coarsePointer?.matches ||
    noHover?.matches ||
    connection?.saveData === true
  ) {
    return "lite";
  }

  return "full";
}

function clamp(value: number, minimum: number, maximum: number) {
  return Math.min(Math.max(value, minimum), maximum);
}

function formatCssNumber(value: number) {
  const rounded = Math.round(value * 1000) / 1000;
  return String(Object.is(rounded, -0) ? 0 : rounded);
}

function restoreDatasetValue(
  element: HTMLElement,
  key: keyof DOMStringMap,
  previousValue: string | undefined,
) {
  if (previousValue === undefined) {
    delete element.dataset[key];
  } else {
    element.dataset[key] = previousValue;
  }
}

export function MarketingMotionController() {
  const pathname = usePathname();

  useEffect(() => {
    const root = document.documentElement;
    const site = document.querySelector<HTMLElement>(".marketing-site");
    if (!site) {
      return;
    }

    const previousRoute = site.dataset.route;
    const previousMotionProfile = site.dataset.motionProfile;
    const previousMotionReady = root.dataset.motionReady;
    const reducedMotion = safeMatchMedia(reducedMotionQuery);
    const slowUpdate = safeMatchMedia(slowUpdateQuery);
    const coarsePointer = safeMatchMedia(coarsePointerQuery);
    const noHover = safeMatchMedia(noHoverQuery);
    const connection = (navigator as NavigatorWithConnection).connection;
    const elements = Array.from(
      site.querySelectorAll<HTMLElement>(motionSelector),
    );
    const loops = elements.filter((element) =>
      element.hasAttribute("data-motion-loop"),
    );
    const intersectingLoops = new Set<HTMLElement>();
    const previousLoopStates = new Map<HTMLElement, string | undefined>();
    const previousStyleVariables = new Map<HTMLElement, Map<string, string>>();

    let observer: IntersectionObserver | undefined;
    let profile = resolveMotionProfile(
      reducedMotion,
      slowUpdate,
      coarsePointer,
      noHover,
      connection,
    );
    let pendingPointer: PendingPointer | undefined;
    let scheduledFrame: ScheduledFrame | undefined;
    let activePointerField: HTMLElement | undefined;
    let activeMagnetic: HTMLElement | undefined;

    site.dataset.route = pathname;
    site.dataset.motionProfile = profile;

    const rememberStyleVariable = (element: HTMLElement, property: string) => {
      let properties = previousStyleVariables.get(element);
      if (!properties) {
        properties = new Map();
        previousStyleVariables.set(element, properties);
      }

      if (!properties.has(property)) {
        properties.set(property, element.style.getPropertyValue(property));
      }
    };

    const setStyleVariable = (
      element: HTMLElement,
      property: string,
      value: string,
    ) => {
      rememberStyleVariable(element, property);
      element.style.setProperty(property, value);
    };

    const restoreStyleVariables = (
      element: HTMLElement | undefined,
      properties: readonly string[],
    ) => {
      if (!element) {
        return;
      }

      const previousProperties = previousStyleVariables.get(element);
      properties.forEach((property) => {
        if (!previousProperties?.has(property)) {
          element.style.removeProperty(property);
          return;
        }

        const previousValue = previousProperties.get(property) ?? "";
        if (previousValue) {
          element.style.setProperty(property, previousValue);
        } else {
          element.style.removeProperty(property);
        }
      });
    };

    const setLoopActive = (element: HTMLElement, active: boolean) => {
      if (!previousLoopStates.has(element)) {
        previousLoopStates.set(element, element.dataset.motionActive);
      }
      element.dataset.motionActive = String(active);
    };

    const cancelPointerFrame = () => {
      if (!scheduledFrame) {
        return;
      }

      if (scheduledFrame.usesTimeout) {
        window.clearTimeout(scheduledFrame.id);
      } else if (typeof window.cancelAnimationFrame === "function") {
        window.cancelAnimationFrame(scheduledFrame.id);
      }

      scheduledFrame = undefined;
    };

    const clearPointerEffects = () => {
      pendingPointer = undefined;
      cancelPointerFrame();
      restoreStyleVariables(activePointerField, pointerFieldVariables);
      restoreStyleVariables(activeMagnetic, magneticVariables);
      activePointerField = undefined;
      activeMagnetic = undefined;
    };

    const enhancedPointerEnabled = () =>
      profile === "full" && document.hidden !== true;

    const closestSiteElement = (target: Element, selector: string) => {
      const element = target.closest<HTMLElement>(selector);
      return element && site.contains(element) ? element : undefined;
    };

    const renderPointerEffects = () => {
      scheduledFrame = undefined;
      const pointer = pendingPointer;
      pendingPointer = undefined;

      if (
        !pointer ||
        !enhancedPointerEnabled() ||
        !site.contains(pointer.target)
      ) {
        clearPointerEffects();
        return;
      }

      const pointerField = closestSiteElement(
        pointer.target,
        pointerFieldSelector,
      );
      const magnetic = closestSiteElement(pointer.target, magneticSelector);

      if (activePointerField !== pointerField) {
        restoreStyleVariables(activePointerField, pointerFieldVariables);
        activePointerField = pointerField;
      }
      if (activeMagnetic !== magnetic) {
        restoreStyleVariables(activeMagnetic, magneticVariables);
        activeMagnetic = magnetic;
      }

      if (pointerField) {
        const bounds = pointerField.getBoundingClientRect();
        if (bounds.width > 0 && bounds.height > 0) {
          const localX = clamp(pointer.clientX - bounds.left, 0, bounds.width);
          const localY = clamp(pointer.clientY - bounds.top, 0, bounds.height);
          const percentX = (localX / bounds.width) * 100;
          const percentY = (localY / bounds.height) * 100;
          const progressX = percentX / 50 - 1;
          const progressY = percentY / 50 - 1;

          setStyleVariable(
            pointerField,
            "--pointer-x",
            `${formatCssNumber(percentX)}%`,
          );
          setStyleVariable(
            pointerField,
            "--pointer-y",
            `${formatCssNumber(percentY)}%`,
          );
          setStyleVariable(
            pointerField,
            "--pointer-progress-x",
            formatCssNumber(progressX),
          );
          setStyleVariable(
            pointerField,
            "--pointer-progress-y",
            formatCssNumber(progressY),
          );
          setStyleVariable(
            pointerField,
            "--pointer-shift-x",
            `${formatCssNumber(clamp(progressX * 8, -8, 8))}px`,
          );
          setStyleVariable(
            pointerField,
            "--pointer-shift-y",
            `${formatCssNumber(clamp(progressY * 8, -8, 8))}px`,
          );
        }
      }

      if (magnetic) {
        const bounds = magnetic.getBoundingClientRect();
        if (bounds.width > 0 && bounds.height > 0) {
          const maximumOffset = clamp(
            Number.parseFloat(magnetic.dataset.magnetic ?? "") || 12,
            4,
            24,
          );
          const offsetX = clamp(
            (pointer.clientX - (bounds.left + bounds.width / 2)) * 0.14,
            -maximumOffset,
            maximumOffset,
          );
          const offsetY = clamp(
            (pointer.clientY - (bounds.top + bounds.height / 2)) * 0.14,
            -maximumOffset,
            maximumOffset,
          );

          setStyleVariable(
            magnetic,
            "--magnetic-x",
            `${formatCssNumber(offsetX)}px`,
          );
          setStyleVariable(
            magnetic,
            "--magnetic-y",
            `${formatCssNumber(offsetY)}px`,
          );
        }
      }
    };

    const schedulePointerFrame = () => {
      if (scheduledFrame) {
        return;
      }

      if (typeof window.requestAnimationFrame === "function") {
        scheduledFrame = {
          id: window.requestAnimationFrame(renderPointerEffects),
          usesTimeout: false,
        };
        return;
      }

      scheduledFrame = {
        id: window.setTimeout(renderPointerEffects, 16),
        usesTimeout: true,
      };
    };

    const handlePointerMove = (event: PointerEvent) => {
      if (
        !enhancedPointerEnabled() ||
        event.pointerType === "touch" ||
        !(event.target instanceof Element)
      ) {
        return;
      }

      pendingPointer = {
        clientX: event.clientX,
        clientY: event.clientY,
        target: event.target,
      };
      schedulePointerFrame();
    };

    const handlePointerLeave = () => {
      clearPointerEffects();
    };

    const connect = () => {
      observer?.disconnect();
      observer = undefined;
      intersectingLoops.clear();
      loops.forEach((element) => setLoopActive(element, false));

      if (
        profile === "reduced" ||
        typeof window.IntersectionObserver !== "function"
      ) {
        elements.forEach((element) => markVisible(element));
        root.dataset.motionReady = "true";
        return;
      }

      const initialViewportEdge = window.innerHeight * 0.92;
      elements.forEach((element) => {
        if (element.getBoundingClientRect().top <= initialViewportEdge) {
          markVisible(element);
        }
      });
      root.dataset.motionReady = "true";

      observer = new IntersectionObserver(
        (entries) => {
          entries.forEach((entry) => {
            const element = entry.target as HTMLElement;

            if (element.hasAttribute("data-motion-loop")) {
              if (entry.isIntersecting) {
                intersectingLoops.add(element);
              } else {
                intersectingLoops.delete(element);
              }
              setLoopActive(
                element,
                entry.isIntersecting &&
                  profile === "full" &&
                  document.hidden !== true,
              );
            }

            if (entry.isIntersecting && element.hasAttribute("data-motion")) {
              markVisible(element);
              if (!element.hasAttribute("data-motion-loop")) {
                observer?.unobserve(element);
              }
            }
          });
        },
        {
          rootMargin: "8% 0px -8%",
          threshold: 0.12,
        },
      );

      elements.forEach((element) => observer?.observe(element));
    };

    const syncCapabilities = () => {
      const previousProfile = profile;
      profile = resolveMotionProfile(
        reducedMotion,
        slowUpdate,
        coarsePointer,
        noHover,
        connection,
      );
      site.dataset.motionProfile = profile;

      if (!enhancedPointerEnabled()) {
        clearPointerEffects();
      }

      if (previousProfile !== profile) {
        connect();
      }
    };

    const handleVisibilityChange = () => {
      if (document.hidden) {
        clearPointerEffects();
      }

      loops.forEach((element) => {
        setLoopActive(
          element,
          document.hidden !== true &&
            profile === "full" &&
            intersectingLoops.has(element),
        );
      });
    };

    connect();

    const removeMediaListeners = [
      listenToMediaQuery(reducedMotion, syncCapabilities),
      listenToMediaQuery(slowUpdate, syncCapabilities),
      listenToMediaQuery(coarsePointer, syncCapabilities),
      listenToMediaQuery(noHover, syncCapabilities),
    ];

    const connectionListener = syncCapabilities as EventListener;
    connection?.addEventListener?.("change", connectionListener);
    site.addEventListener("pointermove", handlePointerMove, { passive: true });
    site.addEventListener("pointerleave", handlePointerLeave);
    document.addEventListener("visibilitychange", handleVisibilityChange);

    return () => {
      observer?.disconnect();
      clearPointerEffects();
      removeMediaListeners.forEach((removeListener) => removeListener());
      connection?.removeEventListener?.("change", connectionListener);
      site.removeEventListener("pointermove", handlePointerMove);
      site.removeEventListener("pointerleave", handlePointerLeave);
      document.removeEventListener("visibilitychange", handleVisibilityChange);

      previousStyleVariables.forEach((properties, element) => {
        properties.forEach((previousValue, property) => {
          if (previousValue) {
            element.style.setProperty(property, previousValue);
          } else {
            element.style.removeProperty(property);
          }
        });
      });

      previousLoopStates.forEach((previousValue, element) => {
        restoreDatasetValue(element, "motionActive", previousValue);
      });

      if (root.dataset.motionReady === "true") {
        restoreDatasetValue(root, "motionReady", previousMotionReady);
      }

      if (site.dataset.motionProfile === profile) {
        restoreDatasetValue(site, "motionProfile", previousMotionProfile);
      }

      if (site.dataset.route === pathname) {
        restoreDatasetValue(site, "route", previousRoute);
      }
    };
  }, [pathname]);

  return null;
}
