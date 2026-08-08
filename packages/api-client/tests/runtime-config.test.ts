import { describe, expect, it } from "vitest";

import { resolveStayZaApiBaseUrl } from "../src/index";

describe("StayZa API runtime configuration", () => {
  it.each(["development", "test"])(
    "uses the loopback default only in %s",
    (nodeEnvironment) => {
      expect(resolveStayZaApiBaseUrl({ NODE_ENV: nodeEnvironment })).toBe(
        "http://localhost:8000",
      );
    },
  );

  it("accepts and normalizes an exact production HTTPS origin", () => {
    expect(
      resolveStayZaApiBaseUrl({
        NODE_ENV: "production",
        NEXT_PUBLIC_STAYZA_API_URL: "https://api.stayza.ai/",
      }),
    ).toBe("https://api.stayza.ai");
  });

  it("fails closed when the production origin is absent", () => {
    expect(() => resolveStayZaApiBaseUrl({ NODE_ENV: "production" })).toThrow(
      "NEXT_PUBLIC_STAYZA_API_URL",
    );
  });

  it.each([
    "http://api.stayza.ai",
    "https://localhost:8000",
    "https://localhost.:8000",
    "https://foo.localhost.:8000",
    "https://127.0.0.1:8000",
    "https://[::1]:8000",
    "https://[::]:8000",
    "https://[::ffff:127.0.0.1]:8000",
    "https://user:password@api.stayza.ai",
    "https://api.stayza.ai/v1",
    "https://api.stayza.ai?tenant=demo",
    "https://api.stayza.ai/#fragment",
    "javascript:alert(1)",
    "not a URL",
  ])("rejects an unsafe production API origin: %s", (apiUrl) => {
    expect(() =>
      resolveStayZaApiBaseUrl({
        NODE_ENV: "production",
        NEXT_PUBLIC_STAYZA_API_URL: apiUrl,
      }),
    ).toThrow("NEXT_PUBLIC_STAYZA_API_URL");
  });
});
