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

test.describe("approved public route contract", () => {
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

test("homepage navigation stays sticky without covering the hero on desktop or mobile", async ({
  page,
}) => {
  await page.emulateMedia({ reducedMotion: "reduce" });

  for (const viewport of [
    {
      width: 1440,
      height: 900,
      initialHeaderTop: 35.1875,
      stickyTop: 12,
    },
    {
      width: 390,
      height: 844,
      initialHeaderTop: 15.1875,
      stickyTop: 8,
    },
  ]) {
    await page.setViewportSize(viewport);
    await page.goto(origin);
    const header = page.locator(".marketing-header");
    const hero = page.locator(".marketing-home-hero__frame");
    const before = await header.boundingBox();
    const heroBefore = await hero.boundingBox();
    expect(before).not.toBeNull();
    expect(heroBefore).not.toBeNull();
    expect(
      Math.abs((before?.y ?? -1) - viewport.initialHeaderTop),
    ).toBeLessThanOrEqual(1.5);
    expect(
      (before?.y ?? 0) + (before?.height ?? 0),
      `${viewport.width}px header overlaps the hero`,
    ).toBeLessThanOrEqual(heroBefore?.y ?? 0);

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

    if (viewport.width > 1000) {
      await expect(
        header.getByRole("link", { name: "Explore demo" }),
      ).toBeVisible();
    } else {
      await expect(
        header.getByRole("button", { name: "Open navigation" }),
      ).toBeVisible();
    }
  }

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
  const workspace = page.locator(".marketing-product-console");
  await expect(hero).toHaveAttribute("data-motion-active", "true");

  await workspace.scrollIntoViewIfNeeded();
  await expect(workspace).toHaveAttribute("data-motion-visible", "true");
  await expect(workspace).toHaveAttribute("data-motion-active", "true");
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
    return {
      animationName: chat ? getComputedStyle(chat).animationName : null,
      motionScale: motionSurface ? getComputedStyle(motionSurface).scale : null,
      motionTranslate: motionSurface
        ? getComputedStyle(motionSurface).translate
        : null,
      scrollBehavior: getComputedStyle(document.documentElement).scrollBehavior,
    };
  });
  expect(motionState.animationName).toBe("none");
  expect(motionState.scrollBehavior).toBe("auto");
  expect(["none", "1"]).toContain(motionState.motionScale);
  expect(["none", "0px"]).toContain(motionState.motionTranslate);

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
      "/how-it-works",
      "/demo",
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

test("mobile footer controls meet the minimum target size", async ({
  page,
}) => {
  await page.setViewportSize({ height: 568, width: 320 });
  await page.emulateMedia({ reducedMotion: "reduce" });
  await page.goto(origin);

  const footerLinks = page.locator(".marketing-footer a");
  await footerLinks.first().scrollIntoViewIfNeeded();
  for (let index = 0; index < (await footerLinks.count()); index += 1) {
    const link = footerLinks.nth(index);
    const box = await link.boundingBox();
    expect(box, `footer link ${index} is not rendered`).not.toBeNull();
    expect(
      box?.width ?? 0,
      `footer link ${index} target width`,
    ).toBeGreaterThanOrEqual(44);
    expect(
      box?.height ?? 0,
      `footer link ${index} target height`,
    ).toBeGreaterThanOrEqual(44);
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
