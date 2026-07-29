import { afterEach, describe, expect, it, vi } from "vitest";

import {
  getPublicLeadIntakeConfig,
  hasPublicConversationChannel,
} from "./lead-intake-config";

afterEach(() => {
  vi.unstubAllEnvs();
});

describe("public lead-intake configuration", () => {
  it("reports no public conversation channel when intake and email are absent", () => {
    expect(
      hasPublicConversationChannel({
        apiBaseUrl: null,
        contactEmail: null,
        enabled: false,
      }),
    ).toBe(false);
  });

  it("accepts either an enabled API route or a verified email fallback", () => {
    expect(
      hasPublicConversationChannel({
        apiBaseUrl: "https://api.stayza.example",
        contactEmail: null,
        enabled: true,
      }),
    ).toBe(true);
    expect(
      hasPublicConversationChannel({
        apiBaseUrl: null,
        contactEmail: "founder@stayza.example",
        enabled: false,
      }),
    ).toBe(true);
  });

  it("rejects malformed contact and insecure remote API configuration", () => {
    vi.stubEnv("NEXT_PUBLIC_STAYZA_CONTACT_EMAIL", "not-an-email");
    vi.stubEnv("NEXT_PUBLIC_STAYZA_API_URL", "http://api.stayza.example");
    vi.stubEnv("NEXT_PUBLIC_STAYZA_LEAD_INTAKE_ENABLED", "true");

    expect(getPublicLeadIntakeConfig()).toEqual({
      apiBaseUrl: null,
      contactEmail: null,
      enabled: false,
    });
  });

  it("allows a normalized HTTPS API and verified contact email", () => {
    vi.stubEnv(
      "NEXT_PUBLIC_STAYZA_CONTACT_EMAIL",
      "  founder@stayza.example  ",
    );
    vi.stubEnv(
      "NEXT_PUBLIC_STAYZA_API_URL",
      "https://api.stayza.example/public?discard=true#discard",
    );
    vi.stubEnv("NEXT_PUBLIC_STAYZA_LEAD_INTAKE_ENABLED", "true");

    expect(getPublicLeadIntakeConfig()).toEqual({
      apiBaseUrl: "https://api.stayza.example/public",
      contactEmail: "founder@stayza.example",
      enabled: true,
    });
  });
});
