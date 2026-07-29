"use client";

import { usePathname } from "next/navigation";
import { useEffect } from "react";

const motionSelector = "[data-motion], [data-motion-loop]";

function markVisible(element: HTMLElement) {
  if (element.hasAttribute("data-motion")) {
    element.dataset.motionVisible = "true";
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
    const previousMotionReady = root.dataset.motionReady;
    const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)");
    const elements = Array.from(
      site.querySelectorAll<HTMLElement>(motionSelector),
    );
    let observer: IntersectionObserver | undefined;

    site.dataset.route = pathname;

    const connect = () => {
      observer?.disconnect();

      if (reducedMotion.matches || !("IntersectionObserver" in window)) {
        elements.forEach((element) => {
          markVisible(element);
          if (element.hasAttribute("data-motion-loop")) {
            element.dataset.motionActive = "false";
          }
        });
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
              element.dataset.motionActive = String(entry.isIntersecting);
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

    connect();
    reducedMotion.addEventListener("change", connect);

    return () => {
      observer?.disconnect();
      reducedMotion.removeEventListener("change", connect);

      if (root.dataset.motionReady === "true") {
        if (previousMotionReady === undefined) {
          delete root.dataset.motionReady;
        } else {
          root.dataset.motionReady = previousMotionReady;
        }
      }

      if (site.dataset.route === pathname) {
        if (previousRoute === undefined) {
          delete site.dataset.route;
        } else {
          site.dataset.route = previousRoute;
        }
      }
    };
  }, [pathname]);

  return null;
}
