import AxeBuilder from "@axe-core/playwright";
import { expect, test, type Page, type Route } from "@playwright/test";

const apiOrigin = "http://localhost:8000";
const marketingOrigin = "http://localhost:3000";
const hotelOrigin = "http://localhost:3001";
const adminOrigin = "http://localhost:3002";

const session = {
  absolute_expires_at: "2026-07-16T09:00:00+00:00",
  audience: "app",
  created_at: "2026-07-15T09:00:00+00:00",
  current: true,
  id: "11111111-1111-4111-8111-111111111111",
  idle_expires_at: "2026-07-15T10:00:00+00:00",
  last_seen_at: "2026-07-15T09:15:00+00:00",
  mfa_level: "none",
} as const;

const organizations = [
  {
    created_at: "2026-07-15T09:00:00+00:00",
    currency: "INR",
    default_locale: "en-IN",
    display_name: "Ocean View Resort",
    id: "aaaaaaaa-aaaa-4aaa-8aaa-aaaaaaaaaaaa",
    legal_name: "Ocean View Resort Private Limited",
    slug: "ocean-view-resort",
    status: "active",
    timezone: "Asia/Kolkata",
    updated_at: "2026-07-15T09:00:00+00:00",
    version: 1,
  },
  {
    created_at: "2026-07-15T09:00:00+00:00",
    currency: "INR",
    default_locale: "en-IN",
    display_name: "Harbour House",
    id: "bbbbbbbb-bbbb-4bbb-8bbb-bbbbbbbbbbbb",
    legal_name: "Harbour House Private Limited",
    slug: "harbour-house",
    status: "active",
    timezone: "Asia/Kolkata",
    updated_at: "2026-07-15T09:00:00+00:00",
    version: 1,
  },
] as const;

function json(route: Route, body: unknown, status = 200) {
  return route.fulfill({
    body: JSON.stringify(body),
    contentType: "application/json",
    headers: {
      "Access-Control-Allow-Credentials": "true",
      "Access-Control-Allow-Origin": route.request().headers().origin ?? "*",
      "X-Request-ID": "e2e-request",
      "X-Trace-ID": "e2e-trace",
    },
    status,
  });
}

function apiError(route: Route, code: string, message: string, status: number) {
  return json(
    route,
    {
      error: {
        code,
        field_errors: [],
        message,
        retryable: false,
        support_reference: "e2e-support",
      },
    },
    status,
  );
}

async function mockCsrf(page: Page) {
  await page.route(`${apiOrigin}/api/v1/security/csrf`, (route) =>
    json(route, { csrf_token: "e2e-csrf", expires_in: 900 }),
  );
}

async function mockHotelFoundation(page: Page) {
  await page.route(`${apiOrigin}/api/v1/auth/session`, (route) =>
    json(route, session),
  );
  await page.route(
    /^http:\/\/localhost:8000\/api\/v1\/organizations(?:\?.*)?$/,
    (route) => json(route, { items: organizations, next_cursor: null }),
  );
  await page.route(
    /^http:\/\/localhost:8000\/api\/v1\/organizations\/[^/]+\/properties(?:\?.*)?$/,
    (route) => {
      const organizationId = route.request().url().split("/").at(-2);
      return json(route, {
        items: [
          {
            address: {},
            code: organizationId === organizations[0].id ? "OVR" : "HH",
            contact: {},
            created_at: "2026-07-15T09:00:00+00:00",
            currency: "INR",
            id:
              organizationId === organizations[0].id
                ? "cccccccc-cccc-4ccc-8ccc-cccccccccccc"
                : "dddddddd-dddd-4ddd-8ddd-dddddddddddd",
            name:
              organizationId === organizations[0].id
                ? "Ocean View North Wing"
                : "Harbour House Central",
            organization_id: organizationId,
            status: "active",
            timezone: "Asia/Kolkata",
            updated_at: "2026-07-15T09:00:00+00:00",
            version: 1,
          },
        ],
        next_cursor: null,
      });
    },
  );
}

async function expectNoBlockingAxeViolations(page: Page) {
  const result = await new AxeBuilder({ page }).analyze();
  const blocking = result.violations.filter(
    (violation) =>
      violation.impact === "critical" || violation.impact === "serious",
  );
  expect(blocking, JSON.stringify(blocking, null, 2)).toEqual([]);
}

test("hotel registration uses one chosen contact and a short recoverable flow", async ({
  page,
}) => {
  await mockCsrf(page);
  let registrationBody: unknown;
  let resendBody: unknown;
  let csrfHeader: string | undefined;
  await page.route(`${apiOrigin}/api/v1/auth/register`, (route) => {
    registrationBody = route.request().postDataJSON();
    csrfHeader = route.request().headers()["x-csrf-token"];
    return json(
      route,
      {
        message:
          "If these details can be used, verification instructions will be sent.",
        status: "accepted",
      },
      202,
    );
  });
  await page.route(`${apiOrigin}/api/v1/auth/verification/resend`, (route) => {
    resendBody = route.request().postDataJSON();
    return json(
      route,
      {
        message:
          "If the account still needs verification, new instructions will be sent.",
        status: "accepted",
      },
      202,
    );
  });

  await page.setViewportSize({ height: 844, width: 390 });
  await page.goto(`${marketingOrigin}/register`);
  await expect(page.getByText("Step 1 of 2", { exact: true })).toBeVisible();
  await page.getByLabel("Hotel or organization name").fill("Janhvi Residency");
  await page.getByLabel("Mobile number", { exact: true }).click();
  await expect(page.getByLabel("Work email address")).toHaveCount(0);
  await page
    .getByLabel("Mobile number for verification")
    .fill("+91 98765 43210");
  await page.getByRole("button", { name: "Continue securely" }).click();

  await expect(page.getByText("Step 2 of 2", { exact: true })).toBeVisible();
  await expect(
    page.getByText(/No card or payment is requested/i),
  ).toBeVisible();
  await page
    .getByLabel("Create a password")
    .fill("correct horse battery staple");
  await page.getByRole("button", { name: "Create account" }).click();

  await expect(
    page.getByRole("status", { name: "Account request received" }),
  ).toBeVisible();
  expect(registrationBody).toEqual({
    email: null,
    organization_name: "Janhvi Residency",
    password: "correct horse battery staple",
    phone: "+91 98765 43210",
  });
  expect(csrfHeader).toBe("e2e-csrf");
  await page
    .getByRole("button", { name: "Send a new verification message" })
    .click();
  await expect(
    page.getByText(
      "If the account still needs verification, new instructions will be sent.",
    ),
  ).toBeVisible();
  expect(resendBody).toEqual({ identifier: "+91 98765 43210" });
  await expectNoBlockingAxeViolations(page);
});

test("registration keeps both primary steps visible on common laptop screens", async ({
  page,
}) => {
  for (const viewport of [
    { height: 900, width: 1440 },
    { height: 768, width: 1366 },
  ]) {
    await page.setViewportSize(viewport);
    await page.goto(`${marketingOrigin}/register`);

    const continueButton = page.getByRole("button", {
      name: "Continue securely",
    });
    const continueBox = await continueButton.boundingBox();
    expect(continueBox).not.toBeNull();
    expect(
      (continueBox?.y ?? 0) + (continueBox?.height ?? 0),
      `${viewport.width}x${viewport.height} details action is below the fold`,
    ).toBeLessThanOrEqual(viewport.height);

    await page
      .getByLabel("Hotel or organization name")
      .fill("Janhvi Residency");
    await page.getByLabel("Work email address").fill("owner@example.test");
    await continueButton.click();

    const createButton = page.getByRole("button", { name: "Create account" });
    const createBox = await createButton.boundingBox();
    const backBox = await page
      .getByRole("button", { name: "Back", exact: true })
      .boundingBox();
    expect(createBox).not.toBeNull();
    expect(backBox).not.toBeNull();
    expect(
      (createBox?.y ?? 0) + (createBox?.height ?? 0),
      `${viewport.width}x${viewport.height} account action is below the fold`,
    ).toBeLessThanOrEqual(viewport.height);
    expect(backBox?.height ?? 0).toBeGreaterThanOrEqual(44);
  }
});

test("hotel sign-in is labelled, keyboard usable, CSRF protected, and prevents duplicate submission", async ({
  page,
}) => {
  await mockCsrf(page);
  await mockHotelFoundation(page);
  let loginRequests = 0;
  let loginBody: unknown;
  let csrfHeader: string | undefined;
  await page.route(`${apiOrigin}/api/v1/auth/login`, async (route) => {
    loginRequests += 1;
    loginBody = route.request().postDataJSON();
    csrfHeader = route.request().headers()["x-csrf-token"];
    await new Promise((resolve) => setTimeout(resolve, 150));
    await json(route, { status: "authenticated" });
  });

  await page.goto(`${marketingOrigin}/login`);
  const identifier = page.getByLabel("Email address or phone number");
  const password = page.locator("#login-password");
  await expect(identifier).toHaveAttribute(
    "aria-describedby",
    /login-identifier-hint/,
  );
  await expect(
    page.getByText("Use your verified StayZa account."),
  ).toBeVisible();

  await identifier.fill("owner@example.test");
  await password.fill("correct horse battery staple");
  await page.getByRole("button", { name: "Show password" }).click();
  await expect(password).toHaveAttribute("type", "text");
  await page.getByRole("button", { name: "Hide password" }).click();
  await expect(password).toHaveAttribute("type", "password");

  const submit = page.getByRole("button", { name: "Sign in" });
  await submit.focus();
  await page.keyboard.press("Enter");
  await expect(
    page.getByRole("button", { name: "Signing in…" }),
  ).toBeDisabled();
  await page.keyboard.press("Enter");

  await expect(page).toHaveURL(`${hotelOrigin}/overview`);
  await expect(
    page.getByRole("heading", { name: "Hotel access foundation" }),
  ).toBeVisible();
  expect(loginRequests).toBe(1);
  expect(loginBody).toEqual({
    audience: "app",
    identifier: "owner@example.test",
    password: "correct horse battery staple",
  });
  expect(csrfHeader).toBe("e2e-csrf");
});

test("hotel MFA continuation never renders or stores the challenge token", async ({
  page,
}) => {
  await mockCsrf(page);
  await mockHotelFoundation(page);
  await page.route(`${apiOrigin}/api/v1/auth/login`, (route) =>
    apiError(
      route,
      "AUTH_MFA_REQUIRED",
      "Complete verification to continue.",
      401,
    ),
  );
  await page.route(`${apiOrigin}/api/v1/auth/mfa/verify`, (route) =>
    json(route, { status: "authenticated" }),
  );

  await page.goto(`${marketingOrigin}/login`);
  await page
    .getByLabel("Email address or phone number")
    .fill("manager@example.test");
  await page.locator("#login-password").fill("correct horse battery staple");
  await page.getByRole("button", { name: "Sign in" }).click();
  await expect(
    page.getByText("Complete verification", { exact: true }),
  ).toBeVisible();
  await expect(page.getByText(/authenticator or recovery code/i)).toBeVisible();
  await expect(
    page.getByRole("button", { name: "Use another account" }),
  ).toBeVisible();
  await page.getByLabel("Verification code").fill("123456");
  await page.getByRole("button", { name: "Verify and continue" }).click();
  await expect(page).toHaveURL(`${hotelOrigin}/overview`);
  const storage = await page.evaluate(() => ({
    local: Object.entries(localStorage),
    session: Object.entries(sessionStorage),
  }));
  expect(JSON.stringify(storage)).not.toContain("123456");
});

test("password recovery is generic and reset tokens are not rendered or stored", async ({
  page,
}) => {
  await mockCsrf(page);
  await page.route(`${apiOrigin}/api/v1/auth/forgot-password`, (route) =>
    json(route, { status: "accepted" }, 202),
  );

  await page.goto(`${marketingOrigin}/forgot-password`);
  await page
    .getByLabel("Email address or phone number")
    .fill("unknown@example.test");
  await page.getByRole("button", { name: "Send reset instructions" }).click();
  await expect(
    page.getByText(
      "If an account matches those details, password reset instructions will be sent shortly.",
    ),
  ).toBeVisible();
  await expect(
    page.getByRole("link", { name: "Return to sign in" }),
  ).toHaveAttribute("href", "/login");
  await expect(
    page.getByRole("button", { name: "Use another email or phone" }),
  ).toBeVisible();
  await expect(page.getByLabel("Email address or phone number")).toHaveCount(0);

  const resetToken = "secret-reset-token-that-must-not-render";
  const documentRequests: string[] = [];
  page.on("request", (request) => {
    if (request.resourceType() === "document") {
      documentRequests.push(request.url());
    }
  });
  await page.goto(`${marketingOrigin}/reset-password#token=${resetToken}`);
  await expect(page.locator("#reset-password")).toBeVisible();
  expect(documentRequests.every((url) => !url.includes(resetToken))).toBe(true);
  await expect(page).toHaveURL(`${marketingOrigin}/reset-password`);
  expect(await page.locator("body").innerText()).not.toContain(resetToken);
  const stored = await page.evaluate(() =>
    JSON.stringify({
      local: Object.entries(localStorage),
      session: Object.entries(sessionStorage),
    }),
  );
  expect(stored).not.toContain(resetToken);
});

test("expired hotel sessions recover through the marketing sign-in page", async ({
  page,
}) => {
  await mockCsrf(page);
  await page.route(`${apiOrigin}/api/v1/auth/session`, (route) =>
    apiError(
      route,
      "AUTH_SESSION_EXPIRED",
      "Your session has expired. Sign in again.",
      401,
    ),
  );
  await page.route(
    /^http:\/\/localhost:8000\/api\/v1\/organizations(?:\?.*)?$/,
    (route) => json(route, { items: [], next_cursor: null }),
  );
  await page.route(`${apiOrigin}/api/v1/auth/refresh`, (route) =>
    apiError(
      route,
      "AUTH_SESSION_REVOKED",
      "Your session has ended. Sign in again.",
      401,
    ),
  );

  await page.goto(`${hotelOrigin}/overview`);
  await expect(page).toHaveURL(new RegExp(`^${marketingOrigin}/login`));
  await expect(
    page.getByText("Your session ended. Sign in again to continue safely."),
  ).toBeVisible();
  expect(new URL(page.url()).searchParams.get("returnTo")).toBe(
    `${hotelOrigin}/overview`,
  );
});

test("hotel workspace recovers one expired session without exposing tokens", async ({
  page,
}) => {
  await mockCsrf(page);
  let refreshRequests = 0;
  let refreshed = false;
  await page.route(`${apiOrigin}/api/v1/auth/session`, (route) =>
    refreshed
      ? json(route, session)
      : apiError(
          route,
          "AUTH_SESSION_EXPIRED",
          "Your session has expired. Sign in again.",
          401,
        ),
  );
  await page.route(`${apiOrigin}/api/v1/auth/refresh`, (route) => {
    refreshRequests += 1;
    expect(route.request().headers()["x-csrf-token"]).toBe("e2e-csrf");
    refreshed = true;
    return json(route, { status: "authenticated" });
  });
  await page.route(
    /^http:\/\/localhost:8000\/api\/v1\/organizations(?:\?.*)?$/,
    (route) => json(route, { items: organizations, next_cursor: null }),
  );
  await page.route(
    /^http:\/\/localhost:8000\/api\/v1\/organizations\/[^/]+\/properties(?:\?.*)?$/,
    (route) =>
      json(route, {
        items: [],
        next_cursor: null,
      }),
  );

  await page.goto(`${hotelOrigin}/overview`);

  await expect(
    page.getByRole("heading", { name: "Hotel access foundation" }),
  ).toBeVisible();
  expect(refreshRequests).toBe(1);
  const storage = await page.evaluate(() => ({
    local: Object.entries(localStorage),
    session: Object.entries(sessionStorage),
  }));
  expect(JSON.stringify(storage)).not.toMatch(/token|cookie|bearer/i);
});

test("hotel context comes from the API and team permission denial has a recovery path", async ({
  page,
}) => {
  await mockHotelFoundation(page);
  await page.route(
    /^http:\/\/localhost:8000\/api\/v1\/organizations\/[^/]+\/memberships(?:\?.*)?$/,
    (route) =>
      apiError(
        route,
        "PERMISSION_DENIED",
        "You do not have permission for this action.",
        403,
      ),
  );

  await page.goto(`${hotelOrigin}/overview`);
  await expect(page.getByLabel("Organization")).toHaveValue(
    organizations[0].id,
  );
  await page.getByLabel("Organization").selectOption(organizations[1].id);
  await expect(page.getByLabel("Property")).toContainText(
    "Harbour House Central",
  );
  await page.getByRole("link", { name: "Team" }).first().click();
  await expect(
    page.getByRole("heading", { name: "Team access is restricted" }),
  ).toBeVisible();
  await expect(
    page.getByRole("link", { name: "Review account access" }),
  ).toBeVisible();
});

test("admin uses a separate MFA challenge and protected audience", async ({
  page,
}) => {
  await mockCsrf(page);
  let challengeBody: unknown;
  let appSessionCalls = 0;
  await page.route(`${apiOrigin}/api/v1/auth/mfa/challenge`, (route) => {
    challengeBody = route.request().postDataJSON();
    return json(route, { expires_in: 300, status: "pending" }, 202);
  });
  await page.route(`${apiOrigin}/api/v1/auth/mfa/verify`, (route) =>
    json(route, { status: "authenticated" }),
  );
  await page.route(`${apiOrigin}/api/v1/auth/admin/session`, (route) =>
    json(route, { ...session, audience: "admin", mfa_level: "totp" }),
  );
  await page.route(`${apiOrigin}/api/v1/auth/session`, (route) => {
    appSessionCalls += 1;
    return apiError(
      route,
      "AUTHENTICATION_REQUIRED",
      "Sign in to continue.",
      401,
    );
  });

  await page.goto(`${adminOrigin}/login`);
  await page
    .getByLabel("Email address or phone number")
    .fill("admin@example.test");
  await page.locator("#admin-password").fill("correct horse battery staple");
  await page.getByRole("button", { name: "Continue to verification" }).click();
  await expect(page).toHaveURL(`${adminOrigin}/mfa?challenge=issued`);
  await expect(
    page.getByRole("button", { name: "Verify admin access" }),
  ).toBeEnabled();
  await page.locator("#admin-mfa-code").fill("654321");
  await page.getByRole("button", { name: "Verify admin access" }).click();
  await expect(page).toHaveURL(`${adminOrigin}/status`);
  await expect(
    page.getByRole("heading", { name: "Admin security status" }),
  ).toBeVisible();
  await expect(page.getByText("No implicit hotel access")).toBeVisible();
  expect(challengeBody).toEqual({
    audience: "admin",
    identifier: "admin@example.test",
    password: "correct horse battery staple",
  });
  expect(appSessionCalls).toBe(0);
});

test("auth surfaces reflow, honor reduced motion, pass axe, and support every theme", async ({
  page,
}) => {
  await page.setViewportSize({ height: 900, width: 320 });
  await page.emulateMedia({ reducedMotion: "reduce" });
  await page.goto(`${marketingOrigin}/login`);

  await expect(
    page.getByRole("heading", { name: "Sign in to your hotel workspace" }),
  ).toBeVisible();
  const overflow = await page.evaluate(
    () =>
      document.documentElement.scrollWidth -
      document.documentElement.clientWidth,
  );
  expect(overflow).toBeLessThanOrEqual(1);
  const transitionDuration = await page
    .getByLabel("Email address or phone number")
    .evaluate((element) => getComputedStyle(element).transitionDuration);
  expect(Number.parseFloat(transitionDuration)).toBeLessThanOrEqual(0.001);

  for (const theme of ["Light", "Sunset", "Dark"] as const) {
    await page.getByRole("radio", { name: theme }).click();
    await expectNoBlockingAxeViolations(page);
  }
});
