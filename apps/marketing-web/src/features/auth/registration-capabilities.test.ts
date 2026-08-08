import { describe, expect, it } from "vitest";

import { isPhoneRegistrationEnabled } from "./registration-capabilities";

describe("isPhoneRegistrationEnabled", () => {
  it("keeps the simulator phone path available in development and tests", () => {
    expect(isPhoneRegistrationEnabled({ NODE_ENV: "development" })).toBe(true);
    expect(isPhoneRegistrationEnabled({ NODE_ENV: "test" })).toBe(true);
  });

  it("defaults every production build to email-only onboarding", () => {
    expect(isPhoneRegistrationEnabled({ NODE_ENV: "production" })).toBe(false);
    expect(
      isPhoneRegistrationEnabled({
        NEXT_PUBLIC_STAYZA_AUTH_PHONE_ENABLED: "false",
        NODE_ENV: "production",
      }),
    ).toBe(false);
    expect(
      isPhoneRegistrationEnabled({
        NEXT_PUBLIC_STAYZA_AUTH_PHONE_ENABLED: "TRUE",
        NODE_ENV: "production",
      }),
    ).toBe(false);
  });

  it("requires the exact explicit true flag to expose phone in production", () => {
    expect(
      isPhoneRegistrationEnabled({
        NEXT_PUBLIC_STAYZA_AUTH_PHONE_ENABLED: "true",
        NODE_ENV: "production",
      }),
    ).toBe(true);
  });

  it("allows an explicit false flag to disable the local simulator path", () => {
    expect(
      isPhoneRegistrationEnabled({
        NEXT_PUBLIC_STAYZA_AUTH_PHONE_ENABLED: "false",
        NODE_ENV: "development",
      }),
    ).toBe(false);
  });
});
