"use client";

import { useCallback, useLayoutEffect, useRef, useState } from "react";

const tokenParameter = "token";
type SensitiveTokenStatus = "missing" | "pending" | "present";

function redactTokenFromHistoryState(
  value: unknown,
  token: string,
  seen = new WeakMap<object, unknown>(),
): unknown {
  if (typeof value === "string") {
    return [token, encodeURIComponent(token)].reduce(
      (redacted, secret) =>
        secret === "" ? redacted : redacted.replaceAll(secret, ""),
      value,
    );
  }
  if (value === null || typeof value !== "object") return value;

  const existing = seen.get(value);
  if (existing !== undefined) return existing;

  if (Array.isArray(value)) {
    const redacted: unknown[] = [];
    seen.set(value, redacted);
    for (const item of value) {
      redacted.push(redactTokenFromHistoryState(item, token, seen));
    }
    return redacted;
  }

  const redacted: Record<string, unknown> = {};
  seen.set(value, redacted);
  for (const [key, item] of Object.entries(value)) {
    redacted[key] = redactTokenFromHistoryState(item, token, seen);
  }
  return redacted;
}

export function useSensitiveUrlToken() {
  const tokenRef = useRef<string | null>(null);
  const capturedRef = useRef(false);
  const [status, setStatus] = useState<SensitiveTokenStatus>("pending");

  useLayoutEffect(() => {
    let active = true;
    if (!capturedRef.current) {
      const url = new URL(window.location.href);
      const fragmentParameters = new URLSearchParams(url.hash.slice(1));
      const fragmentToken = fragmentParameters.get(tokenParameter);
      const queryToken = url.searchParams.get(tokenParameter);
      tokenRef.current =
        fragmentToken === null || fragmentToken === "" ? null : fragmentToken;
      capturedRef.current = true;

      // Recovery credentials are accepted only from the URL fragment. Fragments
      // never cross the HTTP boundary, so the initial request, proxy logs, and
      // referrer headers cannot receive the bearer token. Query credentials are
      // deliberately rejected while still being scrubbed from browser history.
      url.searchParams.delete(tokenParameter);
      fragmentParameters.delete(tokenParameter);
      url.hash =
        fragmentParameters.size === 0
          ? ""
          : `#${fragmentParameters.toString()}`;
      const safeLocation = `${url.pathname}${url.search}${url.hash}`;
      const sensitiveTokens = [fragmentToken, queryToken].filter(
        (token): token is string => token !== null && token !== "",
      );
      const safeHistoryState = sensitiveTokens.reduce(
        (state, token) => redactTokenFromHistoryState(state, token),
        window.history.state as unknown,
      );
      window.history.replaceState(safeHistoryState, "", safeLocation);
    }
    queueMicrotask(() => {
      if (active) {
        setStatus(tokenRef.current === null ? "missing" : "present");
      }
    });
    return () => {
      active = false;
    };
  }, []);

  const readToken = useCallback(() => tokenRef.current, []);
  const clearToken = useCallback(() => {
    tokenRef.current = null;
  }, []);

  return { clearToken, readToken, status };
}
