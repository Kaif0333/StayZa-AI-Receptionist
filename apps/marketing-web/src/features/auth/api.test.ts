import { describe, expect, it } from "vitest";

import { getAuthRuntimeConfig, hotelDestination } from "./api";

describe("authentication runtime configuration", () => {
  it.each(["development", "test"])(
    "keeps documented localhost defaults in %s",
    (nodeEnvironment) => {
      expect(
        getAuthRuntimeConfig({
          NODE_ENV: nodeEnvironment,
        }),
      ).toEqual({
        apiBaseUrl: "http://localhost:8000",
        hotelOrigin: "http://localhost:3001",
      });
    },
  );

  it("accepts and normalizes explicit local loopback origins", () => {
    expect(
      getAuthRuntimeConfig({
        NODE_ENV: "development",
        NEXT_PUBLIC_STAYZA_API_URL: "http://127.0.0.1:8000/",
        NEXT_PUBLIC_STAYZA_HOTEL_URL: "http://[::1]:3001/",
      }),
    ).toEqual({
      apiBaseUrl: "http://127.0.0.1:8000",
      hotelOrigin: "http://[::1]:3001",
    });
  });

  it("accepts HTTPS origins in production", () => {
    expect(
      getAuthRuntimeConfig({
        NODE_ENV: "production",
        NEXT_PUBLIC_STAYZA_API_URL: "https://api.stayza.ai/",
        NEXT_PUBLIC_STAYZA_HOTEL_URL: "https://hotel.stayza.ai/",
      }),
    ).toEqual({
      apiBaseUrl: "https://api.stayza.ai",
      hotelOrigin: "https://hotel.stayza.ai",
    });
  });

  it.each([
    {
      environment: {
        NODE_ENV: "production",
        NEXT_PUBLIC_STAYZA_HOTEL_URL: "https://hotel.stayza.ai",
      },
      expectedVariable: "NEXT_PUBLIC_STAYZA_API_URL",
    },
    {
      environment: {
        NODE_ENV: "production",
        NEXT_PUBLIC_STAYZA_API_URL: "https://api.stayza.ai",
      },
      expectedVariable: "NEXT_PUBLIC_STAYZA_HOTEL_URL",
    },
  ])(
    "fails closed when $expectedVariable is absent outside development and test",
    ({ environment, expectedVariable }) => {
      expect(() => getAuthRuntimeConfig(environment)).toThrow(expectedVariable);
    },
  );

  it.each([
    "http://api.stayza.ai",
    "https://localhost:8000",
    "https://127.0.0.1:8000",
    "https://user:password@api.stayza.ai",
    "https://api.stayza.ai/v1",
    "https://api.stayza.ai?tenant=demo",
    "https://api.stayza.ai/#fragment",
    "javascript:alert(1)",
    "not a URL",
  ])("rejects an unsafe production API origin: %s", (apiUrl) => {
    expect(() =>
      getAuthRuntimeConfig({
        NODE_ENV: "production",
        NEXT_PUBLIC_STAYZA_API_URL: apiUrl,
        NEXT_PUBLIC_STAYZA_HOTEL_URL: "https://hotel.stayza.ai",
      }),
    ).toThrow("NEXT_PUBLIC_STAYZA_API_URL");
  });

  it.each([
    "http://hotel.stayza.ai",
    "https://localhost:3001",
    "https://localhost.:3001",
    "https://foo.localhost.:3001",
    "https://[::]:3001",
    "https://[::ffff:127.0.0.1]:3001",
    "https://user:password@hotel.stayza.ai",
    "https://hotel.stayza.ai/workspace",
    "https://hotel.stayza.ai?tenant=demo",
    "data:text/plain,unsafe",
  ])("rejects an unsafe production hotel origin: %s", (hotelUrl) => {
    expect(() =>
      getAuthRuntimeConfig({
        NODE_ENV: "production",
        NEXT_PUBLIC_STAYZA_API_URL: "https://api.stayza.ai",
        NEXT_PUBLIC_STAYZA_HOTEL_URL: hotelUrl,
      }),
    ).toThrow("NEXT_PUBLIC_STAYZA_HOTEL_URL");
  });

  it("does not permit insecure non-loopback HTTP even during local development", () => {
    expect(() =>
      getAuthRuntimeConfig({
        NODE_ENV: "development",
        NEXT_PUBLIC_STAYZA_API_URL: "http://api.stayza.example",
        NEXT_PUBLIC_STAYZA_HOTEL_URL: "http://localhost:3001",
      }),
    ).toThrow("NEXT_PUBLIC_STAYZA_API_URL");
  });
});

describe("hotelDestination", () => {
  it("uses the hotel overview when no return path is provided", () => {
    expect(hotelDestination(null)).toBe("http://localhost:3001/overview");
  });

  it("preserves a relative return path on the configured hotel origin", () => {
    expect(hotelDestination("/bookings?view=today#arrival")).toBe(
      "http://localhost:3001/bookings?view=today#arrival",
    );
  });

  it.each([
    "https://attacker.example/phishing",
    "//attacker.example/phishing",
    "javascript:alert(1)",
    "http://user:password@localhost:3001/overview",
  ])("falls back safely for an unsafe return target: %s", (returnTo) => {
    expect(hotelDestination(returnTo)).toBe("http://localhost:3001/overview");
  });
});
