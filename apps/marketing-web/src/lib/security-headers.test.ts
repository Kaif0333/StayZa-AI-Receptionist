import { describe, expect, it } from "vitest";

import {
  createContentSecurityPolicy,
  createSecurityHeaders,
  isProductionDeployment,
} from "./security-headers";

function asHeaderMap(
  headers: ReadonlyArray<{ key: string; value: string }>,
): Map<string, string> {
  return new Map(headers.map(({ key, value }) => [key, value]));
}

describe("marketing security headers", () => {
  it("applies the baseline to every marketing route through Next.js", async () => {
    const { default: nextConfig } = await import("../../next.config");

    expect(nextConfig.headers).toBeTypeOf("function");
    expect(nextConfig.images?.qualities).toEqual([75, 90]);

    const routes = await nextConfig.headers!();

    expect(routes).toHaveLength(1);
    expect(routes[0]?.source).toBe("/:path*");

    const headers = asHeaderMap(routes[0]?.headers ?? []);
    expect(headers.get("Content-Security-Policy")).toContain(
      "frame-ancestors 'none'",
    );
    expect(headers.get("X-Frame-Options")).toBe("DENY");
    expect(headers.get("X-Content-Type-Options")).toBe("nosniff");
    expect(headers.get("Referrer-Policy")).toBe(
      "strict-origin-when-cross-origin",
    );
    expect(headers.get("Permissions-Policy")).toContain("camera=()");
  });

  it("keeps the CSP compatible with local Next.js development and local assets", () => {
    const policy = createContentSecurityPolicy({
      APP_ENV: "local",
      NODE_ENV: "development",
      NEXT_PUBLIC_STAYZA_API_URL: "http://localhost:8000/path?ignored=true",
    });

    expect(policy).toContain("default-src 'self'");
    expect(policy).toContain("script-src 'self' 'unsafe-inline' 'unsafe-eval'");
    expect(policy).toContain("img-src 'self' data: blob:");
    expect(policy).toContain(
      "connect-src 'self' http://localhost:8000 ws: wss:",
    );
    expect(policy).toContain("object-src 'none'");
    expect(policy).toContain("base-uri 'self'");
    expect(policy).toContain("form-action 'self'");
    expect(policy).toContain("frame-ancestors 'none'");
    expect(policy).not.toContain("upgrade-insecure-requests");
  });

  it("allows the auth client's documented local API fallback", () => {
    const policy = createContentSecurityPolicy({
      APP_ENV: "local",
      NODE_ENV: "development",
    });

    expect(policy).toContain(
      "connect-src 'self' http://localhost:8000 ws: wss:",
    );
  });

  it("does not expose development sockets or localhost APIs in a production-built preview", () => {
    const policy = createContentSecurityPolicy({
      APP_ENV: "preview",
      NODE_ENV: "production",
    });

    expect(policy).toContain("connect-src 'self'");
    expect(policy).not.toContain("http://localhost:8000");
    expect(policy).not.toContain("ws:");
    expect(policy).not.toContain("wss:");
  });

  it("uses a stricter script and transport policy only for an explicit production deployment", () => {
    const policy = createContentSecurityPolicy({
      APP_ENV: "production",
      NODE_ENV: "production",
      NEXT_PUBLIC_STAYZA_API_URL: "https://api.stayza.ai/v1",
    });
    const headers = asHeaderMap(
      createSecurityHeaders({
        APP_ENV: "production",
        NODE_ENV: "production",
        NEXT_PUBLIC_STAYZA_API_URL: "https://api.stayza.ai/v1",
      }),
    );

    expect(policy).toContain("connect-src 'self' https://api.stayza.ai");
    expect(policy).toContain("upgrade-insecure-requests");
    expect(policy).not.toContain("'unsafe-eval'");
    expect(headers.get("Strict-Transport-Security")).toBe(
      "max-age=31536000; includeSubDomains",
    );
  });

  it("does not emit HSTS for local, test, preview, or unspecified deployments", () => {
    for (const appEnvironment of [undefined, "local", "test", "preview"]) {
      const headers = asHeaderMap(
        createSecurityHeaders({
          APP_ENV: appEnvironment,
          NODE_ENV: "production",
        }),
      );

      expect(headers.has("Strict-Transport-Security")).toBe(false);
      expect(isProductionDeployment({ APP_ENV: appEnvironment })).toBe(false);
    }
  });

  it("rejects unsafe or malformed configured API origins from the CSP", () => {
    for (const candidate of [
      "javascript:alert(1)",
      "data:text/plain,unsafe",
      "https://api.stayza.ai\nscript-src *",
      "not a url",
    ]) {
      const policy = createContentSecurityPolicy({
        APP_ENV: "production",
        NODE_ENV: "production",
        NEXT_PUBLIC_STAYZA_API_URL: candidate,
      });

      expect(policy).not.toContain(candidate);
      expect(policy).not.toContain("script-src *");
    }
  });

  it("denies unnecessary browser capabilities", () => {
    const headers = asHeaderMap(
      createSecurityHeaders({ APP_ENV: "local", NODE_ENV: "test" }),
    );
    const permissions = headers.get("Permissions-Policy");

    expect(permissions).toContain("camera=()");
    expect(permissions).toContain("geolocation=()");
    expect(permissions).toContain("microphone=()");
    expect(permissions).toContain("payment=()");
    expect(permissions).toContain("usb=()");
    expect(permissions).not.toContain("web-share");
  });
});
