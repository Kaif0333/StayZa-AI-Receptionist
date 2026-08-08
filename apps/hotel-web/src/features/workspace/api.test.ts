import { describe, expect, it } from "vitest";

import { StayZaApiError } from "@stayza/api-client";

import { getHotelApiBaseUrl, isSessionFailure } from "./api";

describe("hotel API runtime configuration", () => {
  it("uses loopback only for local development and tests", () => {
    expect(getHotelApiBaseUrl({ NODE_ENV: "development" })).toBe(
      "http://localhost:8000",
    );
    expect(getHotelApiBaseUrl({ NODE_ENV: "test" })).toBe(
      "http://localhost:8000",
    );
  });

  it("requires an exact HTTPS API origin in production", () => {
    expect(
      getHotelApiBaseUrl({
        NODE_ENV: "production",
        NEXT_PUBLIC_STAYZA_API_URL: "https://api.stayza.ai/",
      }),
    ).toBe("https://api.stayza.ai");
    expect(() => getHotelApiBaseUrl({ NODE_ENV: "production" })).toThrow(
      "NEXT_PUBLIC_STAYZA_API_URL",
    );
  });

  it.each([
    "http://api.stayza.ai",
    "https://localhost:8000",
    "https://api.stayza.ai/v1",
  ])("rejects an unsafe production origin: %s", (apiUrl) => {
    expect(() =>
      getHotelApiBaseUrl({
        NODE_ENV: "production",
        NEXT_PUBLIC_STAYZA_API_URL: apiUrl,
      }),
    ).toThrow("NEXT_PUBLIC_STAYZA_API_URL");
  });
});

describe("hotel session failure classification", () => {
  it("routes terminal refresh and session failures to sign-in", () => {
    const error = new StayZaApiError(
      {
        code: "AUTH_REFRESH_REUSE_DETECTED",
        field_errors: [],
        message: "Sign in again.",
        retryable: false,
        support_reference: "SZ-AUTH",
      },
      { requestId: "request", status: 401, traceId: "trace" },
    );

    expect(isSessionFailure(error)).toBe(true);
  });
});
