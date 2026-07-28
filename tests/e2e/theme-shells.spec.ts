import { expect, test, type Page } from "@playwright/test";
import AxeBuilder from "@axe-core/playwright";
import { mkdirSync } from "node:fs";
import path from "node:path";

const evidenceDirectory = path.resolve(
  "docs/implementation/evidence/milestone-00/runtime",
);

const applications = [
  {
    name: "marketing",
    origin: "http://localhost:3000",
    title: "StayZa | A careful AI front desk for Indian hotels",
    homeMarker: "Synthetic product preview",
  },
  {
    name: "hotel",
    origin: "http://localhost:3001",
    title: "StayZa Hotel",
    homeMarker: "Synthetic demo data",
  },
  {
    name: "admin",
    origin: "http://localhost:3002",
    title: "StayZa Admin",
    homeMarker: "Synthetic demo data",
  },
] as const;

const themes = [
  { label: "Light", value: "cloud-light" },
  { label: "Sunset", value: "warm-horizon-sunset" },
  { label: "Dark", value: "midnight-stay-dark" },
] as const;

function collectConsoleProblems(page: Page) {
  const problems: string[] = [];
  page.on("console", (message) => {
    if (message.type() === "error" || message.type() === "warning") {
      problems.push(`${message.type()}: ${message.text()}`);
    }
  });
  page.on("pageerror", (error) => problems.push(`pageerror: ${error.message}`));
  return problems;
}

async function expectHydrated(page: Page) {
  await expect(page.locator("html")).toHaveAttribute(
    "data-theme",
    /^(cloud-light|warm-horizon-sunset|midnight-stay-dark)$/,
  );
}

async function expectNoFrameworkErrorOverlay(page: Page) {
  await expect(page.locator("nextjs-portal").getByRole("dialog")).toHaveCount(
    0,
  );
}

async function expectNoBlockingAccessibilityViolations(page: Page) {
  const accessibility = await new AxeBuilder({ page }).analyze();
  const blockingViolations = accessibility.violations.filter(
    (violation) =>
      violation.impact === "serious" || violation.impact === "critical",
  );
  expect(
    blockingViolations,
    JSON.stringify(blockingViolations, null, 2),
  ).toEqual([]);
}

test.beforeAll(() => {
  mkdirSync(evidenceDirectory, { recursive: true });
});

for (const application of applications) {
  test(`${application.name} preview is accessible in all themes`, async ({
    page,
  }) => {
    const consoleProblems = collectConsoleProblems(page);

    await page.goto(`${application.origin}/theme-preview`);

    await expect(page).toHaveTitle(application.title);
    await expect(
      page.getByRole("heading", {
        level: 1,
        name: "A stable shell across every appearance.",
      }),
    ).toBeVisible();
    await expect(
      page.getByText("Synthetic demo data", { exact: true }),
    ).toBeVisible();
    await expectNoFrameworkErrorOverlay(page);
    await expectHydrated(page);

    for (const theme of themes) {
      const control = page.getByRole("radio", { name: theme.label });
      await control.click();
      await expect(page.locator("html")).toHaveAttribute(
        "data-theme",
        theme.value,
      );
      await expect(control).toHaveAttribute("data-state", "on");
      await expectNoBlockingAccessibilityViolations(page);
      await page.screenshot({
        animations: "disabled",
        fullPage: false,
        path: path.join(
          evidenceDirectory,
          `${application.name}-${theme.value}.png`,
        ),
      });
    }

    expect(consoleProblems).toEqual([]);
  });

  test(`${application.name} primary shell is responsive with reduced motion`, async ({
    page,
  }) => {
    const consoleProblems = collectConsoleProblems(page);
    await page.setViewportSize({ height: 800, width: 360 });
    await page.emulateMedia({ reducedMotion: "reduce" });
    await page.goto(application.origin);

    await expect(page.getByRole("heading", { level: 1 })).toBeVisible();
    await expect(
      page.getByText(application.homeMarker, { exact: true }),
    ).toBeVisible();
    await expectHydrated(page);
    await page.getByRole("radio", { name: "Dark" }).click();
    await expect(page.locator("html")).toHaveAttribute(
      "data-theme",
      "midnight-stay-dark",
    );

    const dimensions = await page.evaluate(() => ({
      clientWidth: document.documentElement.clientWidth,
      scrollWidth: document.documentElement.scrollWidth,
    }));
    expect(dimensions.scrollWidth).toBe(dimensions.clientWidth);
    await page.screenshot({
      animations: "disabled",
      fullPage: false,
      path: path.join(evidenceDirectory, `${application.name}-mobile-dark.png`),
    });
    await expect(page.locator("body")).toBeVisible();
    await expectNoFrameworkErrorOverlay(page);
    expect(consoleProblems).toEqual([]);
  });
}
