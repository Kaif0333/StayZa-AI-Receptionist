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
  "/company",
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

const representativeMiddleContent = [
  {
    route: "/product",
    heading: "Three layers, with a visible authority boundary",
    asset: "stayza-synthetic-operations-workspace-v2",
  },
  {
    route: "/solutions",
    heading: "Choose a property context",
    asset: "india-hospitality-contexts-desktop-v2",
    mobileAsset: "india-hospitality-contexts-mobile-v2",
  },
  {
    route: "/pricing",
    heading: "A simple commercial path without payment surprises",
    asset: "verified-commercial-review-v2",
  },
  {
    route: "/resources",
    heading: "Factual starting points for hotel teams",
    asset: "hotel-operations-learning-v2",
  },
  {
    route: "/company",
    heading: "Three principles that should remain true as the company grows",
    asset: "india-hotel-field-discovery-v2",
  },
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
      name: /Answer Every Call. Capture Every Opportunity./i,
    }),
  ).toBeVisible();
  await expect(
    page.getByText("Synthetic product preview", { exact: true }),
  ).toBeVisible();
  await expect(
    page.getByRole("link", { name: /Explore demo/i }).first(),
  ).toBeVisible();
  await expect(
    page.getByRole("link", { name: /Existing customer sign in/i }),
  ).toHaveCount(1);
  await expect(
    page.getByRole("link", { name: "Open the synthetic call demo" }),
  ).toHaveAttribute("href", "/demo#interactive-demo");

  const heroLoaded = await page
    .locator('img[src*="stayza-resort-assistant-hero-v5"]')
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

  for (const asset of [
    "india-hospitality-property-rail-v1",
    "india-first-front-desk-listening-v1",
    "hotel-team-handoff-v1",
  ]) {
    const image = page.locator(`img[src*="${asset}"]`);
    await image.scrollIntoViewIfNeeded();
    await expect(image).toBeVisible();
    await expect
      .poll(() =>
        image.evaluate(
          (element: HTMLImageElement) =>
            element.complete && element.naturalWidth > 0,
        ),
      )
      .toBe(true);
  }
  await page.evaluate(() => window.scrollTo(0, 0));

  const dimensions = await page.evaluate(() => ({
    clientWidth: document.documentElement.clientWidth,
    scrollWidth: document.documentElement.scrollWidth,
  }));
  expect(dimensions.scrollWidth).toBe(dimensions.clientWidth);
  await expectNoBlockingAccessibilityViolations(page);
  expect(consoleProblems).toEqual([]);
});

test.describe("public route candidate contract", () => {
  for (const route of publicRoutes) {
    test(`${route} renders without an account gate or forbidden claim`, async ({
      page,
    }) => {
      const consoleProblems = collectConsoleProblems(page);
      const response = await page.goto(`${origin}${route}`);

      expect(response?.status(), route).toBe(200);
      await expect(page.locator("h1"), route).toHaveCount(1);
      await expect(page.locator("main#main-content"), route).toBeVisible();
      await expect(page.locator(".marketing-site"), route).toHaveAttribute(
        "data-route",
        route,
      );
      if (route === "/") {
        await expect(
          page.locator(".marketing-route-visual"),
          route,
        ).toHaveCount(0);
      } else {
        const routeVisual = page.locator(".marketing-route-visual");
        await expect(routeVisual, route).toHaveCount(1);
        await expect(routeVisual, route).toBeVisible();
        await expect(routeVisual, route).toHaveAttribute(
          "data-variant",
          /^(?!generic$).+/,
        );
      }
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
      expect(consoleProblems).toEqual([]);
    });
  }
});

test("primary sub-pages keep meaningful middle content and editorial media visible", async ({
  page,
}) => {
  const scenarios = [
    {
      motion: "no-preference" as const,
      viewport: { width: 1440, height: 900 },
    },
    {
      motion: "reduce" as const,
      viewport: { width: 390, height: 844 },
    },
  ];

  for (const scenario of scenarios) {
    await page.setViewportSize(scenario.viewport);
    await page.emulateMedia({ reducedMotion: scenario.motion });

    for (const item of representativeMiddleContent) {
      const response = await page.goto(`${origin}${item.route}`);
      expect(response?.status(), item.route).toBe(200);

      const heading = page.getByRole("heading", {
        name: item.heading,
      });
      await heading.scrollIntoViewIfNeeded();
      await expect(heading, item.route).toBeVisible();

      const middleGeometry = await heading.evaluate((element) => {
        const section = element.closest("section");
        const box = section?.getBoundingClientRect();
        const styles = section ? getComputedStyle(section) : null;
        return {
          display: styles?.display ?? null,
          height: box?.height ?? 0,
          opacity: styles?.opacity ?? null,
          visibility: styles?.visibility ?? null,
        };
      });
      expect(middleGeometry.display, item.route).not.toBe("none");
      expect(middleGeometry.visibility, item.route).toBe("visible");
      expect(Number(middleGeometry.opacity), item.route).toBeGreaterThan(0);
      expect(middleGeometry.height, item.route).toBeGreaterThan(120);

      const image = page.locator(`img[src*="${item.asset}"]`);
      await image.scrollIntoViewIfNeeded();
      await expect(image, `${item.route} editorial image`).toBeVisible();
      await expect
        .poll(() =>
          image.evaluate(
            (element: HTMLImageElement) =>
              element.complete && element.naturalWidth > 0,
          ),
        )
        .toBe(true);
      const expectedCurrentAsset =
        scenario.viewport.width <= 992 &&
        "mobileAsset" in item &&
        item.mobileAsset
          ? item.mobileAsset
          : item.asset;
      const imageQuality = await image.evaluate((element: HTMLImageElement) => {
        const currentUrl = new URL(element.currentSrc);
        const caption = element.closest("figure")?.querySelector("figcaption");
        return {
          animationName: getComputedStyle(element).animationName,
          captionPosition: caption ? getComputedStyle(caption).position : null,
          currentSrc: element.currentSrc,
          objectFit: getComputedStyle(element).objectFit,
          requestedWidth: Number(currentUrl.searchParams.get("w") ?? 0),
        };
      });
      expect(imageQuality.currentSrc, item.route).toContain(
        expectedCurrentAsset,
      );
      expect(imageQuality.requestedWidth, item.route).toBeGreaterThanOrEqual(
        scenario.viewport.width <= 992 ? 640 : 1080,
      );
      if (item.route === "/product") {
        expect(imageQuality.animationName, item.route).toBe("none");
        expect(imageQuality.objectFit, item.route).toBe("contain");
      }
      if (scenario.viewport.width <= 992) {
        expect(imageQuality.captionPosition, item.route).toBe("static");
      }

      const dimensions = await page.evaluate(() => ({
        clientWidth: document.documentElement.clientWidth,
        scrollWidth: document.documentElement.scrollWidth,
      }));
      expect(dimensions.scrollWidth, `${item.route} horizontal overflow`).toBe(
        dimensions.clientWidth,
      );
    }
  }
});

test("synthetic demo is deterministic, keyboard-operable, and explicit about limits", async ({
  page,
}) => {
  await page.emulateMedia({ reducedMotion: "no-preference" });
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
  await page.getByRole("button", { name: "Pause" }).click();
  await expect(page.getByRole("button", { name: "Resume" })).toBeVisible();
  await page.getByRole("button", { name: "Resume" }).click();
  await expect(page.getByRole("button", { name: "Pause" })).toBeVisible();
  await page.getByRole("button", { name: "Pause" }).click();
  await page.getByRole("button", { name: "Next step" }).focus();
  await page.keyboard.press("Enter");
  await expect(page.getByText("Step 2 of 8")).toBeVisible();
  await expect(
    page.getByText(/I will check the sample property system/i),
  ).toBeVisible();
  await page.getByRole("button", { name: "Restart" }).click();
  await expect(page.getByText("Step 1 of 8")).toBeVisible();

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
  const compactProductLink = page
    .getByRole("navigation", { name: "Mobile navigation" })
    .getByRole("link", { name: "Product" });
  await compactProductLink.focus();
  await expect(compactProductLink).toBeFocused();
  await page.setViewportSize({ width: 1200, height: 844 });
  await expect(mobileNavigation).toBeHidden();
  await expect(
    page
      .locator(".marketing-header")
      .getByRole("link", { name: "StayZa home" }),
  ).toBeFocused();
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
  await expect(
    page.getByRole("link", { name: /Explore the demo/i }),
  ).toHaveAttribute("href", "/demo#interactive-demo");
  await expect(
    page.getByRole("link", { name: /Review Founding Hotel fit/i }),
  ).toHaveAttribute("href", "/founding-hotels#fit");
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

test("Company navigation, resource cards, FAQ controls, and unavailable-contact labels stay actionable", async ({
  page,
}) => {
  const consoleProblems = collectConsoleProblems(page);
  await page.setViewportSize({ width: 1440, height: 900 });
  await page.goto(origin);
  await page
    .getByRole("navigation", { name: "Primary navigation" })
    .getByRole("link", { name: "Company" })
    .click();
  await expect(page).toHaveURL(`${origin}/company`);
  await expect(
    page.getByRole("heading", {
      level: 1,
      name: /designed to begin with how hotels really work/i,
    }),
  ).toBeVisible();

  await page.goto(`${origin}/resources`);
  const firstResource = page.getByRole("link", { name: /Product guide/i });
  await firstResource.focus();
  await expect(firstResource).toBeFocused();
  const focusPresentation = await firstResource.evaluate((element) => {
    const styles = getComputedStyle(element);
    return {
      boxShadow: styles.boxShadow,
      outlineStyle: styles.outlineStyle,
      outlineWidth: styles.outlineWidth,
    };
  });
  expect(
    focusPresentation.outlineStyle !== "none" &&
      focusPresentation.outlineWidth !== "0px",
  ).toBe(true);
  await page.keyboard.press("Enter");
  await expect(page).toHaveURL(`${origin}/product`);

  await page.goto(`${origin}/resources`);
  await expect(
    page.getByRole("link", { name: /Evaluate the product/i }),
  ).toHaveAttribute("href", "/product");
  await expect(
    page.getByRole("link", { name: /Prepare a property/i }),
  ).toHaveAttribute("href", "/founding-hotels");
  await expect(
    page.getByRole("link", { name: /Review trust and scope/i }),
  ).toHaveAttribute("href", "/security");

  await page.goto(`${origin}/faq`);
  const firstQuestion = page.locator(".marketing-faq-list summary").first();
  await firstQuestion.focus();
  await page.keyboard.press("Enter");
  await expect
    .poll(() =>
      firstQuestion.locator("..").evaluate((element: HTMLDetailsElement) => {
        return element.open;
      }),
    )
    .toBe(true);
  await expect(firstQuestion.locator("..").locator("p")).toBeVisible();
  await page.keyboard.press("Space");
  await expect
    .poll(() =>
      firstQuestion.locator("..").evaluate((element: HTMLDetailsElement) => {
        return element.open;
      }),
    )
    .toBe(false);

  for (const route of [
    "/features",
    "/faq",
    "/security",
    "/privacy",
    "/terms",
  ]) {
    await page.goto(`${origin}${route}`);
    await expect(
      page.getByRole("link", { name: "Check contact availability" }).first(),
      route,
    ).toBeVisible();
  }
  expect(consoleProblems).toEqual([]);
});

test("pricing explains the verified commercial path without exposing checkout", async ({
  page,
}) => {
  await page.goto(`${origin}/pricing`);
  await expect(
    page.getByRole("heading", {
      name: "A simple commercial path without payment surprises",
    }),
  ).toBeVisible();
  await expect(
    page.getByRole("heading", { name: "1. Review fit" }),
  ).toBeVisible();
  await expect(
    page.getByRole("heading", { name: "2. Receive a versioned offer" }),
  ).toBeVisible();
  await expect(
    page.getByRole("heading", { name: "3. Use a verified channel" }),
  ).toBeVisible();
  await expect(
    page.getByRole("heading", {
      name: "4. Activate only after verification",
    }),
  ).toBeVisible();
  await expect(
    page.getByText(/Guest room payments remain separate/i),
  ).toBeVisible();
  await expect(
    page.getByRole("button", { name: /pay|checkout|buy/i }),
  ).toHaveCount(0);
  await expect(
    page.getByRole("link", { name: /\b(pay|checkout|buy)\b/i }),
  ).toHaveCount(0);
  await expect(
    page.locator(
      'a[href*="checkout"], a[href*="stripe"], a[href*="razorpay"], form[action*="checkout"], form[action*="stripe"], form[action*="razorpay"]',
    ),
  ).toHaveCount(0);
  await expectNoBlockingAccessibilityViolations(page);
});

test("homepage navigation stays sticky without covering the hero on desktop or mobile", async ({
  page,
}) => {
  await page.emulateMedia({ reducedMotion: "reduce" });

  for (const viewport of [
    { width: 1440, height: 900, stickyTop: 8 },
    { width: 1366, height: 768, stickyTop: 8 },
  ]) {
    await page.setViewportSize(viewport);
    await page.goto(origin);
    const header = page.locator(".marketing-header");
    const hero = page.locator(".marketing-home-hero__frame");
    const before = await header.boundingBox();
    const heroBefore = await hero.boundingBox();
    expect(before).not.toBeNull();
    expect(heroBefore).not.toBeNull();
    const headerBottom = (before?.y ?? 0) + (before?.height ?? 0);
    const headerToHeroGap = (heroBefore?.y ?? 0) - headerBottom;
    expect(
      headerToHeroGap,
      `${viewport.width}px header overlaps the hero`,
    ).toBeGreaterThanOrEqual(-0.5);
    expect(
      headerToHeroGap,
      `${viewport.width}px header-to-hero gap is too large`,
    ).toBeLessThanOrEqual(8);
    expect(
      (heroBefore?.y ?? 0) + (heroBefore?.height ?? 0),
      `${viewport.width}px hero does not fit in the initial viewport`,
    ).toBeLessThanOrEqual(viewport.height + 1);
    expect(heroBefore?.width ?? 0).toBeGreaterThanOrEqual(1278);
    expect((heroBefore?.width ?? 0) / (heroBefore?.height ?? 1)).toBeCloseTo(
      1.86,
      2,
    );

    await page.evaluate(() => window.scrollTo(0, 900));
    await expect(header).toHaveAttribute("data-scrolled", "true");
    const after = await header.boundingBox();
    expect(after).not.toBeNull();

    expect(Math.abs((after?.width ?? 0) - (before?.width ?? 0))).toBeLessThan(
      1,
    );
    expect(Math.abs((after?.height ?? 0) - (before?.height ?? 0))).toBeLessThan(
      1,
    );
    expect(after?.y ?? -1).toBeGreaterThanOrEqual(0);
    expect(after?.y ?? Infinity).toBeLessThanOrEqual(viewport.stickyTop + 1);

    await expect(
      header.getByRole("link", { name: "Explore demo" }),
    ).toBeVisible();
  }

  await page.setViewportSize({ width: 390, height: 844 });
  await page.goto(origin);
  const mobileHeader = page.locator(".marketing-header");
  const mobileHero = page.locator(".marketing-home-hero__frame");
  const mobileHeroMedia = page.locator(".marketing-home-hero__media");
  const mobileHeroContent = page.locator(".marketing-home-hero__content");
  const mobileHeaderBefore = await mobileHeader.boundingBox();
  const mobileHeroBefore = await mobileHero.boundingBox();
  const mobileHeroMediaBefore = await mobileHeroMedia.boundingBox();
  const mobileHeroContentBefore = await mobileHeroContent.boundingBox();
  expect(mobileHeaderBefore).not.toBeNull();
  expect(mobileHeroBefore).not.toBeNull();
  expect(mobileHeroMediaBefore).not.toBeNull();
  expect(mobileHeroContentBefore).not.toBeNull();
  expect(
    (mobileHeaderBefore?.y ?? 0) + (mobileHeaderBefore?.height ?? 0),
    "390px header overlaps the intentionally scrollable mobile hero",
  ).toBeLessThanOrEqual(mobileHeroBefore?.y ?? 0);
  expect(
    mobileHeroContentBefore?.y ?? 0,
    "390px content should follow the image instead of being washed out over it",
  ).toBeGreaterThanOrEqual(
    (mobileHeroMediaBefore?.y ?? 0) + (mobileHeroMediaBefore?.height ?? 0) - 56,
  );
  expect(
    await page
      .locator(".marketing-home-hero__content h1")
      .evaluate((element) =>
        Number.parseFloat(getComputedStyle(element).fontSize),
      ),
    "390px hero heading remains readable",
  ).toBeGreaterThanOrEqual(38);
  await expect(
    mobileHeader.getByRole("button", { name: "Open navigation" }),
  ).toBeVisible();

  await page.setViewportSize({ width: 1440, height: 900 });
  await page.goto(`${origin}/product`);
  await page.evaluate(() => window.scrollTo(0, 600));
  const innerHeader = page.locator(".marketing-header");
  const innerBox = await innerHeader.boundingBox();
  expect(innerBox?.y ?? -1).toBeGreaterThanOrEqual(0);
  expect(innerBox?.y ?? Infinity).toBeLessThanOrEqual(1);
});

test("every public internal link resolves and every fragment target exists", async ({
  page,
}) => {
  test.setTimeout(180_000);
  const links = new Set<string>();

  for (const route of publicRoutes) {
    await page.goto(`${origin}${route}`);
    const routeLinks = await page
      .locator("a[href]")
      .evaluateAll((anchors) =>
        anchors.map((anchor) => (anchor as HTMLAnchorElement).href),
      );
    for (const href of routeLinks) {
      const url = new URL(href);
      if (url.origin === origin) links.add(url.toString());
    }
  }

  for (const href of links) {
    const url = new URL(href);
    const response = await page.request.get(
      `${url.origin}${url.pathname}${url.search}`,
      { timeout: 15_000 },
    );
    expect(response.status(), href).toBeLessThan(400);

    if (url.hash !== "") {
      await page.goto(href);
      await expect(
        page.locator(
          `[id=${JSON.stringify(decodeURIComponent(url.hash.slice(1)))}]`,
        ),
        `${href} has no matching fragment target`,
      ).toHaveCount(1);
    }
  }
});

test("normal motion activates only visible ambient scenes and reveals finite surfaces", async ({
  page,
}) => {
  await page.emulateMedia({ reducedMotion: "no-preference" });
  await page.setViewportSize({ width: 1440, height: 900 });
  await page.goto(origin);

  const hero = page.locator(".marketing-home-hero");
  const heroFrame = page.locator(".marketing-home-hero__frame");
  const heroMedia = page.locator(".marketing-home-hero__media");
  const workspace = page.locator(".marketing-product-console");
  await expect(hero).toHaveAttribute("data-motion-active", "true");
  await expect(heroFrame).not.toHaveAttribute("data-spatial-stage");
  await expect(heroFrame).not.toHaveAttribute("data-pointer-field");
  await expect(heroMedia).not.toHaveAttribute("data-spatial-scroll");

  const heroTransformBefore = await heroMedia.evaluate(
    (element) => getComputedStyle(element).transform,
  );
  await page.evaluate(() => window.scrollTo(0, 420));
  await expect
    .poll(() => page.evaluate(() => window.scrollY))
    .toBeGreaterThan(0);
  await expect
    .poll(() =>
      heroMedia.evaluate((element) => getComputedStyle(element).transform),
    )
    .toBe(heroTransformBefore);
  expect(
    await page.evaluate(
      () => getComputedStyle(document.documentElement).scrollSnapType,
    ),
  ).toBe("none");

  await workspace.scrollIntoViewIfNeeded();
  await expect(workspace).toHaveAttribute("data-motion-visible", "true");
  await expect(workspace).toHaveAttribute("data-motion-active", "true");
  await expect(workspace).toHaveAttribute(
    "data-spatial-scroll",
    "product-console",
  );
  await expect
    .poll(() =>
      workspace.evaluate((element) => getComputedStyle(element).animationName),
    )
    .toContain("marketing-spatial-console-enter");
  await expect(hero).toHaveAttribute("data-motion-active", "false");

  const featureCard = page.locator(".marketing-feature-card").first();
  await featureCard.scrollIntoViewIfNeeded();
  await expect(featureCard).toHaveAttribute("data-motion-visible", "true");
  const transitionProperties = await featureCard.evaluate(
    (element) => getComputedStyle(element).transitionProperty,
  );
  expect(transitionProperties).toContain("transform");
  await featureCard.hover();
  await expect
    .poll(() =>
      featureCard.evaluate((element) => getComputedStyle(element).transform),
    )
    .not.toBe("none");

  await page.goto(`${origin}/product`);
  const routeHeroMedia = page.locator('[data-spatial-scroll="route-hero"]');
  await expect
    .poll(() =>
      routeHeroMedia.evaluate(
        (element) => getComputedStyle(element).animationName,
      ),
    )
    .toContain("marketing-spatial-route-enter");
  const authorityStep = page
    .locator(".marketing-authority-narrative__step")
    .first();
  await authorityStep.scrollIntoViewIfNeeded();
  await expect
    .poll(() =>
      authorityStep.evaluate(
        (element) => getComputedStyle(element).animationName,
      ),
    )
    .toBe("marketing-authority-step-focus");
  const authorityCard = authorityStep.locator(
    '[data-spatial-scroll="authority-card"]',
  );
  await expect
    .poll(() =>
      authorityCard.evaluate(
        (element) => getComputedStyle(element).animationName,
      ),
    )
    .toContain("marketing-spatial-authority-enter");
});

test("motion preferences preserve static content and compact navigation remains reachable", async ({
  page,
}) => {
  await page.emulateMedia({ reducedMotion: "reduce" });

  for (const viewport of [
    { height: 896, width: 414 },
    { height: 844, width: 390 },
    { height: 568, width: 320 },
  ]) {
    await page.setViewportSize(viewport);
    await page.goto(origin);
    const secondChat = await page
      .locator('.marketing-hero-chat[data-sequence="two"]')
      .boundingBox();
    const voicePreview = await page
      .locator(".marketing-hero-voice")
      .boundingBox();
    const heroNote = await page.locator(".marketing-hero-note").boundingBox();
    expect(secondChat, `${viewport.width}px guest chat`).not.toBeNull();
    expect(voicePreview, `${viewport.width}px voice preview`).not.toBeNull();
    expect(heroNote, `${viewport.width}px hero note`).not.toBeNull();
    expect(
      (secondChat?.y ?? 0) + (secondChat?.height ?? 0),
      `${viewport.width}px guest chat and voice preview overlap`,
    ).toBeLessThanOrEqual(voicePreview?.y ?? 0);
    expect(
      (voicePreview?.y ?? 0) + (voicePreview?.height ?? 0),
      `${viewport.width}px voice preview and hero note overlap`,
    ).toBeLessThanOrEqual(heroNote?.y ?? 0);

    const signalViewport = page.locator(".marketing-signal-rail__viewport");
    await signalViewport.scrollIntoViewIfNeeded();
    const signalLayout = await signalViewport.evaluate((viewportElement) => {
      const viewportRect = viewportElement.getBoundingClientRect();
      const items = Array.from(
        viewportElement.querySelectorAll(
          ".marketing-signal-rail__sequence:first-child .marketing-signal-rail__item",
        ),
      ).map((item) => {
        const rect = item.getBoundingClientRect();
        return { left: rect.left, right: rect.right };
      });

      return {
        items,
        left: viewportRect.left,
        right: viewportRect.right,
      };
    });
    expect(signalLayout.items).toHaveLength(5);
    for (const [index, item] of signalLayout.items.entries()) {
      expect(
        item.left,
        `${viewport.width}px signal ${index} starts inside its viewport`,
      ).toBeGreaterThanOrEqual(signalLayout.left - 1);
      expect(
        item.right,
        `${viewport.width}px signal ${index} ends inside its viewport`,
      ).toBeLessThanOrEqual(signalLayout.right + 1);
    }
  }

  const tableScrollHint = page.getByText(
    "Swipe sideways to review each outcome",
    { exact: true },
  );
  await tableScrollHint.scrollIntoViewIfNeeded();
  await expect(tableScrollHint).toBeVisible();
  await page.evaluate(() => window.scrollTo(0, 0));

  const motionState = await page.evaluate(() => {
    const chat = document.querySelector(".marketing-hero-chat");
    const motionSurface = document.querySelector<HTMLElement>("[data-motion]");
    const spatialSurface = document.querySelector<HTMLElement>(
      "[data-spatial-scroll]",
    );
    return {
      animationName: chat ? getComputedStyle(chat).animationName : null,
      motionScale: motionSurface ? getComputedStyle(motionSurface).scale : null,
      motionTranslate: motionSurface
        ? getComputedStyle(motionSurface).translate
        : null,
      scrollBehavior: getComputedStyle(document.documentElement).scrollBehavior,
      spatialAnimationName: spatialSurface
        ? getComputedStyle(spatialSurface).animationName
        : null,
      spatialTransform: spatialSurface
        ? getComputedStyle(spatialSurface).transform
        : null,
    };
  });
  expect(motionState.animationName).toBe("none");
  expect(motionState.scrollBehavior).toBe("auto");
  expect(["none", "1"]).toContain(motionState.motionScale);
  expect(["none", "0px"]).toContain(motionState.motionTranslate);
  expect(motionState.spatialAnimationName).toBe("none");
  expect(motionState.spatialTransform).toBe("none");

  await page.getByRole("button", { name: "Open navigation" }).click();
  const mobileMenu = page.locator(".marketing-mobile-menu");
  await expect(
    page.getByRole("navigation", { name: "Mobile navigation" }),
  ).toBeVisible();
  const menuBox = await mobileMenu.boundingBox();
  expect(menuBox?.x ?? -1).toBeGreaterThanOrEqual(0);
  expect((menuBox?.x ?? 0) + (menuBox?.width ?? 0)).toBeLessThanOrEqual(320);
  expect(menuBox?.y ?? -1).toBeGreaterThanOrEqual(0);
  expect((menuBox?.y ?? 0) + (menuBox?.height ?? 0)).toBeLessThanOrEqual(568);

  const dimensions = await page.evaluate(() => ({
    clientWidth: document.documentElement.clientWidth,
    scrollWidth: document.documentElement.scrollWidth,
  }));
  expect(dimensions.scrollWidth).toBe(dimensions.clientWidth);
  await expectNoBlockingAccessibilityViolations(page);
});

test("compact route visuals keep every scene above its disclosure", async ({
  page,
}) => {
  await page.emulateMedia({ reducedMotion: "reduce" });

  for (const viewport of [
    { height: 900, width: 1440 },
    { height: 896, width: 414 },
    { height: 800, width: 320 },
  ]) {
    await page.setViewportSize(viewport);

    for (const route of [
      "/product",
      "/features",
      "/solutions",
      "/how-it-works",
      "/pricing",
      "/demo",
      "/company",
      "/resources",
      "/terms",
      "/faq",
    ]) {
      await page.goto(`${origin}${route}`);
      const visual = page.locator(".marketing-route-visual");
      const layout = await visual.evaluate((element) => {
        const scene = element.querySelector(
          ".marketing-route-visual__canvas > :last-child",
        );
        const caption = element.querySelector(
          ".marketing-route-visual__caption",
        );
        const aside = element.nextElementSibling;
        const sceneBox = scene?.getBoundingClientRect();
        const captionBox = caption?.getBoundingClientRect();
        const visualBox = element.getBoundingClientRect();
        const asideBox = aside?.getBoundingClientRect();

        return {
          asideTop: asideBox?.top ?? null,
          captionTop: captionBox?.top ?? null,
          sceneBottom: sceneBox ? sceneBox.bottom : null,
          visualBottom: visualBox.bottom,
          visualTop: visualBox.top,
        };
      });

      expect(layout.sceneBottom, `${route} ${viewport.width}px scene`).not.toBe(
        null,
      );
      expect(
        layout.captionTop,
        `${route} ${viewport.width}px caption`,
      ).not.toBe(null);
      expect(
        layout.sceneBottom ?? 0,
        `${route} ${viewport.width}px scene overlaps its caption`,
      ).toBeLessThanOrEqual(layout.captionTop ?? 0);

      if (layout.asideTop !== null) {
        expect(
          layout.visualBottom,
          `${route} ${viewport.width}px visual overlaps its disclosure`,
        ).toBeLessThanOrEqual(layout.asideTop);
        expect(
          layout.visualTop,
          `${route} ${viewport.width}px visual top`,
        ).toBeGreaterThanOrEqual(0);
      }

      const dimensions = await page.evaluate(() => ({
        clientWidth: document.documentElement.clientWidth,
        scrollWidth: document.documentElement.scrollWidth,
      }));
      expect(dimensions.scrollWidth, `${route} horizontal overflow`).toBe(
        dimensions.clientWidth,
      );
    }
  }
});

test("footer remains semantic, aligned, and operable across breakpoints", async ({
  page,
}) => {
  const navigationGroups = [
    "Product",
    "Solutions",
    "Programs",
    "Resources and help",
    "Trust and legal",
  ] as const;

  await page.emulateMedia({ reducedMotion: "reduce" });

  for (const viewport of [
    { columns: 6, height: 900, width: 1440 },
    { columns: 3, height: 1000, width: 820 },
    { columns: 2, height: 844, width: 390 },
    { columns: 1, height: 568, width: 320 },
  ]) {
    await page.setViewportSize(viewport);
    await page.goto(origin);

    const footer = page.getByRole("contentinfo", { name: "StayZa footer" });
    await footer.scrollIntoViewIfNeeded();
    await expect(footer).toBeVisible();
    await footer.evaluate((element) =>
      window.scrollTo({ left: 0, top: (element as HTMLElement).offsetTop }),
    );
    const stickyClearance = await page.evaluate(() => {
      const header = document
        .querySelector(".marketing-header")
        ?.getBoundingClientRect();
      const brand = document
        .querySelector(".marketing-footer__brand")
        ?.getBoundingClientRect();
      return {
        brandTop: brand?.top ?? 0,
        headerBottom: header?.bottom ?? 0,
      };
    });
    expect(
      stickyClearance.brandTop,
      `${viewport.width}px sticky header overlaps the footer brand`,
    ).toBeGreaterThanOrEqual(stickyClearance.headerBottom);

    for (const group of navigationGroups) {
      const navigation = footer.getByRole("navigation", {
        name: group,
        exact: true,
      });
      await expect(navigation).toBeVisible();
      await expect(navigation.locator("h2")).toHaveCSS(
        "text-transform",
        "none",
      );
    }

    const layout = await footer.evaluate((element) => {
      const footerBox = element.getBoundingClientRect();
      const grid = element.querySelector<HTMLElement>(
        ".marketing-footer__grid",
      );
      const copyright = element.querySelector<HTMLElement>(
        ".marketing-footer__bottom > p",
      );
      const disclosure = element.querySelector<HTMLElement>(
        ".marketing-footer__disclosure",
      );
      const controls = Array.from(
        element.querySelectorAll<HTMLElement>("a, button"),
      ).map((control) => {
        const box = control.getBoundingClientRect();
        return {
          bottom: box.bottom,
          height: box.height,
          left: box.left,
          right: box.right,
          width: box.width,
        };
      });
      const contentBoxes = Array.from(
        element.querySelectorAll<HTMLElement>(
          ".marketing-footer__grid > *, .marketing-footer__bottom > *",
        ),
      ).map((item) => {
        const box = item.getBoundingClientRect();
        return { left: box.left, right: box.right };
      });
      const copyrightBox = copyright?.getBoundingClientRect();
      const disclosureBox = disclosure?.getBoundingClientRect();
      const bottomItemsOverlap =
        copyrightBox && disclosureBox
          ? copyrightBox.left < disclosureBox.right &&
            copyrightBox.right > disclosureBox.left &&
            copyrightBox.top < disclosureBox.bottom &&
            copyrightBox.bottom > disclosureBox.top
          : true;

      return {
        bottomItemsOverlap,
        columns: getComputedStyle(grid!).gridTemplateColumns.split(" ").length,
        contentInsideFooter: contentBoxes.every(
          (box) =>
            box.left >= footerBox.left - 1 && box.right <= footerBox.right + 1,
        ),
        controls,
        horizontalOverflow:
          document.documentElement.scrollWidth -
          document.documentElement.clientWidth,
      };
    });

    expect(layout.columns, `${viewport.width}px footer columns`).toBe(
      viewport.columns,
    );
    expect(layout.contentInsideFooter).toBe(true);
    expect(layout.bottomItemsOverlap).toBe(false);
    expect(layout.horizontalOverflow).toBe(0);

    if (viewport.width <= 390) {
      for (const [index, control] of layout.controls.entries()) {
        expect(
          control.width,
          `${viewport.width}px footer control ${index} width`,
        ).toBeGreaterThanOrEqual(44);
        expect(
          control.height,
          `${viewport.width}px footer control ${index} height`,
        ).toBeGreaterThanOrEqual(44);
      }
    }

    await expect(
      footer.getByText("© 2026 StayZa.", { exact: false }),
    ).toBeVisible();
    await expectNoBlockingAccessibilityViolations(page);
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
