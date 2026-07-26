import AxeBuilder from "@axe-core/playwright";
import { expect, test, type Page } from "@playwright/test";
import { mkdirSync } from "node:fs";
import path from "node:path";

const origin = "http://localhost:3000";
const evidenceDirectory = path.resolve(
  "docs/implementation/evidence/milestone-02/screenshots",
);
const captureVisualEvidence =
  process.env.STAYZA_CAPTURE_M02_EVIDENCE === "true";

const publicRoutes = [
  "/",
  "/product",
  "/features",
  "/solutions",
  "/solutions/hotels",
  "/solutions/villas",
  "/solutions/lodges",
  "/solutions/hostels",
  "/solutions/pgs",
  "/solutions/resorts",
  "/solutions/service-apartments",
  "/how-it-works",
  "/pricing",
  "/demo",
  "/founding-hotels",
  "/pilot",
  "/security",
  "/resources",
  "/faq",
  "/contact",
  "/help",
  "/privacy",
  "/terms",
  "/get-started",
] as const;

const forbiddenClaims = [
  "Always Perfect",
  "100% accurate",
  "zero missed calls",
  "never miss",
  "500+ hotels",
  "ISO certified",
  "PCI certified",
  "guaranteed revenue",
  "guaranteed bookings",
  "bank-grade",
  "fully autonomous",
  "production-ready",
  "live at hotels",
] as const;

function collectConsoleProblems(page: Page) {
  const problems: string[] = [];
  page.on("console", (message) => {
    if (message.type() === "error") {
      problems.push(`console: ${message.text()}`);
    }
  });
  page.on("pageerror", (error) => problems.push(`pageerror: ${error.message}`));
  return problems;
}

async function expectNoBlockingAccessibilityViolations(page: Page) {
  const accessibility = await new AxeBuilder({ page }).analyze();
  const blocking = accessibility.violations.filter(
    ({ impact }) => impact === "serious" || impact === "critical",
  );
  expect(blocking, JSON.stringify(blocking, null, 2)).toEqual([]);
}

test.beforeAll(() => {
  if (captureVisualEvidence) {
    mkdirSync(evidenceDirectory, { recursive: true });
  }
});

test("public homepage matches the approved product boundary in all themes", async ({
  page,
}) => {
  const consoleProblems = collectConsoleProblems(page);
  await page.setViewportSize({ width: 1440, height: 1000 });
  await page.goto(origin);

  await expect(page).toHaveTitle(
    "StayZa | A careful AI front desk for Indian hotels",
  );
  await expect(
    page.getByRole("heading", {
      level: 1,
      name: /Every enquiry, handled with care/i,
    }),
  ).toBeVisible();
  await expect(
    page.getByText("Synthetic product preview", { exact: true }),
  ).toBeVisible();
  await expect(
    page.getByRole("link", { name: /Explore the synthetic demo/i }).first(),
  ).toBeVisible();
  await expect(
    page.getByRole("link", { name: /Existing customer sign in/i }),
  ).toHaveCount(1);

  const heroLoaded = await page
    .locator('img[src*="stayza-resort-assistant-hero-v1"]')
    .evaluate(
      (image: HTMLImageElement) => image.complete && image.naturalWidth > 0,
    );
  expect(heroLoaded).toBe(true);
  const brandLoaded = await page
    .locator("header .marketing-brand__icon")
    .evaluate(
      (image: HTMLImageElement) => image.complete && image.naturalWidth > 0,
    );
  expect(brandLoaded).toBe(true);
  const fontsReady = await page.evaluate(async () => {
    const [bodyFaces, displayFaces] = await Promise.all([
      document.fonts.load('400 1rem "Inter Variable"', "StayZa"),
      document.fonts.load('800 1rem "Manrope Variable"', "StayZa"),
    ]);
    return {
      body: bodyFaces.length > 0,
      computedBody: getComputedStyle(document.body).fontFamily,
      display: displayFaces.length > 0,
    };
  });
  expect(fontsReady.body).toBe(true);
  expect(fontsReady.display).toBe(true);
  expect(fontsReady.computedBody).toContain("Inter Variable");

  const screenshotByTheme = {
    Dark: "public-home-desktop-dark-final.png",
    Light: "public-home-desktop-viewport-final.png",
    Sunset: "public-home-desktop-sunset-final.png",
  } as const;
  for (const theme of ["Light", "Sunset", "Dark"] as const) {
    await page.getByRole("radio", { name: theme }).click();
    await expect(page.getByRole("radio", { name: theme })).toHaveAttribute(
      "data-state",
      "on",
    );
    if (captureVisualEvidence) {
      await page.screenshot({
        animations: "disabled",
        path: path.join(evidenceDirectory, screenshotByTheme[theme]),
      });
      if (theme === "Dark") {
        await page.screenshot({
          animations: "disabled",
          fullPage: true,
          path: path.join(
            evidenceDirectory,
            "public-home-desktop-dark-full-final.jpg",
          ),
          quality: 82,
          type: "jpeg",
        });
      }
    }
  }

  const dimensions = await page.evaluate(() => ({
    clientWidth: document.documentElement.clientWidth,
    scrollWidth: document.documentElement.scrollWidth,
  }));
  expect(dimensions.scrollWidth).toBe(dimensions.clientWidth);
  await expectNoBlockingAccessibilityViolations(page);
  expect(consoleProblems).toEqual([]);
});

test("every approved public route renders without an account gate or forbidden claim", async ({
  page,
}) => {
  const consoleProblems = collectConsoleProblems(page);

  for (const route of publicRoutes) {
    const response = await page.goto(`${origin}${route}`);
    expect(response?.status(), route).toBe(200);
    await expect(page.locator("h1"), route).toHaveCount(1);
    await expect(page.locator("main#main-content"), route).toBeVisible();
    expect(page.url(), route).not.toContain("/login");
    const body = (await page.locator("body").innerText()).toLocaleLowerCase(
      "en-IN",
    );
    for (const claim of forbiddenClaims) {
      expect(
        body.includes(claim.toLocaleLowerCase("en-IN")),
        `${route} contains forbidden claim: ${claim}`,
      ).toBe(false);
    }
    const dimensions = await page.evaluate(() => ({
      clientWidth: document.documentElement.clientWidth,
      scrollWidth: document.documentElement.scrollWidth,
    }));
    expect(dimensions.scrollWidth, `${route} horizontal overflow`).toBe(
      dimensions.clientWidth,
    );
    await expectNoBlockingAccessibilityViolations(page);
  }

  expect(consoleProblems).toEqual([]);
});

test("synthetic demo is deterministic, keyboard-operable, and explicit about limits", async ({
  page,
}) => {
  await page.emulateMedia({ reducedMotion: "reduce" });
  await page.goto(`${origin}/demo`);

  await expect(page.getByText("Synthetic demonstration only")).toBeVisible();
  await expect(
    page.getByText(/No live call, provider, WhatsApp message/i),
  ).toBeVisible();
  if (captureVisualEvidence) {
    await page.screenshot({
      animations: "disabled",
      path: path.join(evidenceDirectory, "public-demo-desktop-light-final.png"),
    });
  }
  await page.getByRole("button", { name: "Start demo" }).focus();
  await page.keyboard.press("Enter");
  await expect(page.getByText("Step 1 of 8")).toBeVisible();
  await page.getByRole("button", { name: "Next step" }).focus();
  await page.keyboard.press("Enter");
  await expect(page.getByText("Step 2 of 8")).toBeVisible();
  await expect(
    page.getByText(/I will check the sample property system/i),
  ).toBeVisible();

  await expectNoBlockingAccessibilityViolations(page);
});

test("mobile navigation and privacy-safe contact routing work without overflow", async ({
  page,
}) => {
  await page.setViewportSize({ width: 390, height: 844 });
  await page.emulateMedia({ reducedMotion: "reduce" });
  await page.goto(origin);
  if (captureVisualEvidence) {
    await page.screenshot({
      animations: "disabled",
      path: path.join(
        evidenceDirectory,
        "public-home-mobile-viewport-final.png",
      ),
    });
  }

  const menuButton = page.getByRole("button", { name: "Open navigation" });
  const mobileNavigation = page.getByRole("navigation", {
    name: "Mobile navigation",
    includeHidden: true,
  });
  await expect(mobileNavigation).toBeHidden();
  await menuButton.click();
  await expect(
    page.getByRole("navigation", { name: "Mobile navigation" }),
  ).toBeVisible();
  await page.keyboard.press("Escape");
  await expect(mobileNavigation).toBeHidden();
  await expect(menuButton).toBeFocused();

  await menuButton.click();
  await page.setViewportSize({ width: 1200, height: 844 });
  await expect(mobileNavigation).toBeHidden();
  await page.setViewportSize({ width: 390, height: 844 });
  await expect(mobileNavigation).toBeHidden();
  await menuButton.click();
  await page
    .getByRole("navigation", { name: "Mobile navigation" })
    .getByRole("link", { name: "Solutions" })
    .click();
  await expect(page).toHaveURL(`${origin}/solutions`);

  await page.goto(`${origin}/contact`);
  await expect(page.locator("form")).toHaveCount(0);
  await expect(
    page.getByRole("heading", {
      name: /Choose the conversation that matches your property/i,
    }),
  ).toBeVisible();
  const dimensions = await page.evaluate(() => ({
    clientWidth: document.documentElement.clientWidth,
    scrollWidth: document.documentElement.scrollWidth,
  }));
  expect(dimensions.scrollWidth).toBe(dimensions.clientWidth);
  await expectNoBlockingAccessibilityViolations(page);
  if (captureVisualEvidence) {
    await page.screenshot({
      animations: "disabled",
      fullPage: true,
      path: path.join(evidenceDirectory, "public-contact-mobile.png"),
    });
  }
});

test("demo and Founding Hotel forms fail closed without an enabled intake", async ({
  page,
}) => {
  for (const route of ["/demo", "/founding-hotels"]) {
    await page.goto(`${origin}${route}`);
    await expect(
      page.getByRole("heading", { name: "Online requests are paused" }),
    ).toBeVisible();
    await expect(page.locator("form.marketing-lead-form")).toHaveCount(0);
    await expect(
      page.getByRole("link", { name: "privacy notice" }),
    ).toBeVisible();
    await expect(
      page.getByText(/NEXT_PUBLIC|environment variable/i),
    ).toHaveCount(0);
  }
});
