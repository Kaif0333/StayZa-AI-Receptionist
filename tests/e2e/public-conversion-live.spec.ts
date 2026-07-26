import { expect, test } from "@playwright/test";

const origin = "http://localhost:3000";
const livePublicConversion =
  process.env.NEXT_PUBLIC_STAYZA_LEAD_INTAKE_ENABLED === "true" &&
  process.env.NEXT_PUBLIC_STAYZA_ANALYTICS_ENABLED === "true";

test.describe("enabled public conversion boundary", () => {
  test.skip(
    !livePublicConversion,
    "Runs only in the explicit local lead-and-analytics acceptance profile.",
  );

  test("analytics waits for opt-in and stores only an explicit preference", async ({
    page,
  }) => {
    const analyticsRequests: string[] = [];
    page.on("request", (request) => {
      if (request.url().endsWith("/api/v1/public/analytics")) {
        analyticsRequests.push(request.postData() ?? "");
      }
    });

    await page.goto(origin);
    await expect(
      page.getByRole("complementary", {
        name: "Anonymous analytics preference",
      }),
    ).toBeVisible();
    expect(analyticsRequests).toEqual([]);

    const analyticsResponse = page.waitForResponse(
      (response) =>
        response.url().endsWith("/api/v1/public/analytics") &&
        response.request().method() === "POST",
    );
    await page
      .getByRole("button", { name: "Allow anonymous analytics" })
      .click();
    expect((await analyticsResponse).status()).toBe(202);
    expect(analyticsRequests).toHaveLength(1);
    expect(JSON.parse(analyticsRequests[0] ?? "{}")).toEqual({
      consent_given: true,
      consent_version: "stayza-public-analytics-v1",
      event_name: "page_view",
      route_path: "/",
    });
    const storageKeys = await page.evaluate(() => ({
      localKeys: Object.keys(localStorage).sort(),
      sessionKeys: Object.keys(sessionStorage).sort(),
    }));
    expect(storageKeys.localKeys).toEqual(
      storageKeys.localKeys.includes("stayza-theme") ? ["stayza-theme"] : [],
    );
    expect(
      storageKeys.sessionKeys.every((key) =>
        key.startsWith("__next_debug_channel:"),
      ),
    ).toBe(true);
    const consentCookie = (await page.context().cookies()).find(
      (cookie) => cookie.name === "stayza_public_analytics",
    );
    expect(consentCookie?.value).toBe("stayza-public-analytics-v1.granted");
  });

  test("a synthetic business lead completes the real encrypted intake path", async ({
    page,
  }) => {
    await page.goto(`${origin}/demo`);
    await page.getByRole("button", { name: "No thanks" }).click();
    const form = page.locator("form.marketing-lead-form");
    await expect(form).toBeVisible();

    await page.getByLabel("Your name").fill("Synthetic Acceptance Owner");
    await page
      .getByLabel("Work email")
      .fill(`synthetic-${Date.now()}@example.in`);
    await page.getByLabel("Business phone").fill("+91 90000 00000");
    await page.getByLabel("Property name").fill("Synthetic Acceptance Hotel");
    await page.getByLabel("City and state").fill("Mysuru, Karnataka");
    await page.getByLabel("Property type").selectOption("hotel");
    await page.getByLabel("Approximate room count").selectOption("31_50");
    await page.getByLabel("Where enquiries arrive today").selectOption("mixed");
    await page.getByLabel("How should we contact you?").selectOption("email");
    await page
      .getByLabel("What would you like StayZa to understand?")
      .fill(
        "Synthetic acceptance request for the secure public conversion path.",
      );
    await page
      .getByRole("checkbox", {
        name: /I agree that StayZa may use these business contact details/i,
      })
      .check();

    const leadResponse = page.waitForResponse(
      (response) =>
        response.url().endsWith("/api/v1/public/leads") &&
        response.request().method() === "POST",
    );
    await page.getByRole("button", { name: "Request a guided demo" }).click();
    expect((await leadResponse).status()).toBe(202);
    await expect(
      page.getByRole("status", { name: "Request received" }),
    ).toBeVisible();
    await expect(page.getByLabel("Your name")).toHaveValue("");
  });
});
