import { createHmac } from "node:crypto";
import { readFileSync } from "node:fs";
import { resolve } from "node:path";

import { expect, test } from "@playwright/test";

interface FixtureAccount {
  audience: "admin" | "app";
  email: string;
  id: string;
  password: string;
  recovery_codes?: string[];
  totp_manual_entry_key?: string;
}

interface FixtureOrganization {
  display_name: string;
  id: string;
}

interface LocalAuthFixture {
  accounts: Record<
    "admin" | "agent" | "manager" | "owner" | "support",
    FixtureAccount
  >;
  organizations: Record<"internal" | "primary", FixtureOrganization>;
  schema_version: number;
  synthetic: boolean;
}

interface TenantErrorEnvelope {
  error: {
    code: string;
  };
}

test.use({ screenshot: "off", trace: "off", video: "off" });

const fixture = JSON.parse(
  readFileSync(
    resolve(process.cwd(), ".runtime/auth/local-auth-fixtures.json"),
    "utf8",
  ),
) as LocalAuthFixture;

function decodeBase32(value: string): Buffer {
  const alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ234567";
  let bits = "";
  for (const character of value.replaceAll("=", "").toUpperCase()) {
    const index = alphabet.indexOf(character);
    if (index < 0) throw new Error("Invalid synthetic TOTP fixture");
    bits += index.toString(2).padStart(5, "0");
  }
  const bytes: number[] = [];
  for (let offset = 0; offset + 8 <= bits.length; offset += 8) {
    bytes.push(Number.parseInt(bits.slice(offset, offset + 8), 2));
  }
  return Buffer.from(bytes);
}

function totp(secret: string, timestamp = Date.now()): string {
  const counter = Math.floor(timestamp / 30_000);
  const message = Buffer.alloc(8);
  message.writeBigUInt64BE(BigInt(counter));
  const digest = createHmac("sha1", decodeBase32(secret))
    .update(message)
    .digest();
  const offset = digest[digest.length - 1]! & 0x0f;
  const binary =
    ((digest[offset]! & 0x7f) << 24) |
    ((digest[offset + 1]! & 0xff) << 16) |
    ((digest[offset + 2]! & 0xff) << 8) |
    (digest[offset + 3]! & 0xff);
  return String(binary % 1_000_000).padStart(6, "0");
}

test.beforeAll(() => {
  expect(fixture.synthetic).toBe(true);
  expect(fixture.schema_version).toBe(1);
});

test("synthetic owner completes the real login and protected hotel journey", async ({
  page,
}) => {
  const owner = fixture.accounts.owner;
  await page.goto("http://localhost:3000/login");
  await page.getByLabel("Email address or phone number").fill(owner.email);
  await page.locator("#login-password").fill(owner.password);
  await page.getByRole("button", { name: "Sign in" }).click();

  await expect(page).toHaveURL("http://localhost:3001/overview");
  await expect(
    page.getByRole("heading", { name: "Hotel access foundation" }),
  ).toBeVisible();
  await expect(page.getByLabel("Organization")).toContainText(
    "Ocean View Synthetic Hotel",
  );
  await expect(page.getByLabel("Property")).toContainText(
    "Ocean View North Wing",
  );
});

test("synthetic administrator completes the real separate MFA journey", async ({
  page,
}) => {
  const admin = fixture.accounts.admin;
  if (admin.totp_manual_entry_key === undefined) {
    throw new Error("Synthetic admin MFA fixture is missing");
  }
  await page.goto("http://localhost:3002/login");
  await page.getByLabel("Email address or phone number").fill(admin.email);
  await page.locator("#admin-password").fill(admin.password);
  await page.getByRole("button", { name: "Continue to verification" }).click();

  await expect(page).toHaveURL("http://localhost:3002/mfa?challenge=issued");
  await page.locator("#admin-mfa-code").fill(totp(admin.totp_manual_entry_key));
  await page.getByRole("button", { name: "Verify admin access" }).click();

  await expect(page).toHaveURL("http://localhost:3002/status");
  await expect(
    page.getByRole("heading", { name: "Admin security status" }),
  ).toBeVisible();
  await expect(page.getByText("No implicit hotel access")).toBeVisible();

  const tenantResponse = await page.request.get(
    `http://localhost:8000/api/v1/organizations/${fixture.organizations.primary.id}/properties`,
    { headers: { Origin: "http://localhost:3001" } },
  );
  expect(tenantResponse.status()).toBe(401);
  const tenantPayload = (await tenantResponse.json()) as TenantErrorEnvelope;
  expect(tenantPayload.error.code).toBe("AUTH_SESSION_EXPIRED");

  const wrongOriginResponse = await page.request.get(
    `http://localhost:8000/api/v1/organizations/${fixture.organizations.primary.id}/properties`,
    { headers: { Origin: "http://localhost:3002" } },
  );
  expect(wrongOriginResponse.status()).toBe(401);
  const wrongOriginPayload =
    (await wrongOriginResponse.json()) as TenantErrorEnvelope;
  expect(wrongOriginPayload.error.code).toBe("AUTHENTICATION_REQUIRED");
});
