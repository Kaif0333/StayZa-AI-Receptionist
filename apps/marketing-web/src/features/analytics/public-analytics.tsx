"use client";

import { usePathname } from "next/navigation";
import { BarChart3, ShieldCheck, X } from "lucide-react";
import { useCallback, useEffect, useRef, useState } from "react";

import type { PublicAnalyticsConfig } from "./analytics-config";
import {
  PUBLIC_ANALYTICS_EVENT,
  PUBLIC_ANALYTICS_SETTINGS_EVENT,
  type PublicAnalyticsEventName,
} from "./analytics-events";

const CONSENT_COOKIE = "stayza_public_analytics";
const CONSENT_VERSION = "stayza-public-analytics-v1";
const COOKIE_MAX_AGE_SECONDS = 60 * 60 * 24 * 180;

type ConsentChoice = "denied" | "granted" | "unknown";

function readConsent(): ConsentChoice {
  const prefix = `${CONSENT_COOKIE}=`;
  const value = document.cookie
    .split(";")
    .map((part) => part.trim())
    .find((part) => part.startsWith(prefix))
    ?.slice(prefix.length);
  return value === `${CONSENT_VERSION}.granted`
    ? "granted"
    : value === `${CONSENT_VERSION}.denied`
      ? "denied"
      : "unknown";
}

function writeConsent(choice: Exclude<ConsentChoice, "unknown">) {
  const secure = window.location.protocol === "https:" ? "; Secure" : "";
  document.cookie = `${CONSENT_COOKIE}=${CONSENT_VERSION}.${choice}; Path=/; Max-Age=${COOKIE_MAX_AGE_SECONDS}; SameSite=Lax${secure}`;
}

async function readCsrfToken(apiBaseUrl: string, signal: AbortSignal) {
  const response = await fetch(`${apiBaseUrl}/api/v1/security/csrf`, {
    cache: "no-store",
    credentials: "include",
    headers: { Accept: "application/json" },
    method: "GET",
    referrerPolicy: "no-referrer",
    signal,
  });
  if (!response.ok) {
    return null;
  }
  const body = (await response.json()) as { csrf_token?: unknown };
  return typeof body.csrf_token === "string" ? body.csrf_token : null;
}

async function sendEvent(
  config: PublicAnalyticsConfig,
  eventName: PublicAnalyticsEventName,
  routePath: string,
) {
  if (!config.apiBaseUrl) {
    return;
  }
  const controller = new AbortController();
  const timeout = window.setTimeout(() => controller.abort(), 4000);
  try {
    const csrfToken = await readCsrfToken(config.apiBaseUrl, controller.signal);
    if (!csrfToken) {
      return;
    }
    await fetch(`${config.apiBaseUrl}/api/v1/public/analytics`, {
      body: JSON.stringify({
        consent_given: true,
        consent_version: CONSENT_VERSION,
        event_name: eventName,
        route_path: routePath,
      }),
      credentials: "include",
      headers: {
        Accept: "application/json",
        "Content-Type": "application/json",
        "X-CSRF-Token": csrfToken,
      },
      keepalive: true,
      method: "POST",
      referrerPolicy: "no-referrer",
      signal: controller.signal,
    });
  } catch {
    // Analytics is optional and must never block or degrade the public journey.
  } finally {
    window.clearTimeout(timeout);
  }
}

export function PublicAnalytics({ config }: { config: PublicAnalyticsConfig }) {
  const pathname = usePathname();
  const [choice, setChoice] = useState<ConsentChoice>("unknown");
  const [settingsOpen, setSettingsOpen] = useState(false);
  const lastTrackedPath = useRef<string | null>(null);

  const record = useCallback(
    (eventName: PublicAnalyticsEventName, routePath: string) => {
      if (choice !== "granted") {
        return;
      }
      void sendEvent(config, eventName, routePath);
    },
    [choice, config],
  );

  useEffect(() => {
    if (!config.enabled) {
      return;
    }
    const frame = window.requestAnimationFrame(() => setChoice(readConsent()));
    return () => window.cancelAnimationFrame(frame);
  }, [config.enabled]);

  useEffect(() => {
    if (
      choice === "granted" &&
      pathname &&
      lastTrackedPath.current !== pathname
    ) {
      lastTrackedPath.current = pathname;
      record("page_view", pathname);
    }
  }, [choice, pathname, record]);

  useEffect(() => {
    const handleEvent = (event: Event) => {
      const detail = (event as CustomEvent<{ eventName?: unknown }>).detail;
      if (
        typeof detail?.eventName === "string" &&
        ["lead_form_started", "lead_form_submitted", "primary_cta"].includes(
          detail.eventName,
        )
      ) {
        record(detail.eventName as PublicAnalyticsEventName, pathname);
      }
    };
    const openSettings = () => setSettingsOpen(true);
    window.addEventListener(PUBLIC_ANALYTICS_EVENT, handleEvent);
    window.addEventListener(PUBLIC_ANALYTICS_SETTINGS_EVENT, openSettings);
    return () => {
      window.removeEventListener(PUBLIC_ANALYTICS_EVENT, handleEvent);
      window.removeEventListener(PUBLIC_ANALYTICS_SETTINGS_EVENT, openSettings);
    };
  }, [pathname, record]);

  useEffect(() => {
    const handleTrackedClick = (event: MouseEvent) => {
      const target = event.target;
      if (
        target instanceof Element &&
        target.closest<HTMLElement>('[data-analytics-event="primary_cta"]')
      ) {
        record("primary_cta", pathname);
      }
    };
    document.addEventListener("click", handleTrackedClick);
    return () => document.removeEventListener("click", handleTrackedClick);
  }, [pathname, record]);

  if (!config.enabled || (choice !== "unknown" && !settingsOpen)) {
    return null;
  }

  const choose = (nextChoice: Exclude<ConsentChoice, "unknown">) => {
    writeConsent(nextChoice);
    setChoice(nextChoice);
    setSettingsOpen(false);
  };

  return (
    <aside
      aria-label="Anonymous analytics preference"
      className="marketing-analytics-consent"
    >
      <div className="marketing-analytics-consent__icon">
        <BarChart3 aria-hidden="true" size={22} />
      </div>
      <div className="marketing-analytics-consent__copy">
        <strong>Help us improve this website?</strong>
        <p>
          With your permission, StayZa records only coarse page and conversion
          counts. No visitor ID, fingerprint, referrer, query, form content, or
          third-party tracker is used.
        </p>
        <span>
          <ShieldCheck aria-hidden="true" size={15} />
          Your choice does not affect access.
        </span>
      </div>
      <div className="marketing-analytics-consent__actions">
        <button
          className="marketing-button marketing-button--primary"
          onClick={() => choose("granted")}
          type="button"
        >
          Allow anonymous analytics
        </button>
        <button
          className="marketing-button marketing-button--secondary"
          onClick={() => choose("denied")}
          type="button"
        >
          No thanks
        </button>
      </div>
      {settingsOpen ? (
        <button
          aria-label="Close analytics settings"
          className="marketing-analytics-consent__close"
          onClick={() => setSettingsOpen(false)}
          type="button"
        >
          <X aria-hidden="true" size={19} />
        </button>
      ) : null}
    </aside>
  );
}
