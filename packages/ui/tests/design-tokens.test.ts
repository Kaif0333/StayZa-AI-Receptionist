import { existsSync, readFileSync } from "node:fs";
import { dirname, resolve } from "node:path";
import { fileURLToPath } from "node:url";

import { describe, expect, it } from "vitest";

const root = resolve(dirname(fileURLToPath(import.meta.url)), "../../..");
const tokens = JSON.parse(
  readFileSync(resolve(root, "machine/design-tokens.json"), "utf8"),
) as {
  brand: Record<string, string>;
  themes: Record<string, Record<string, string>>;
};

const requiredThemeTokens = [
  "page",
  "pageSecondary",
  "surface",
  "surfaceRaised",
  "textPrimary",
  "textSecondary",
  "textMuted",
  "border",
  "borderStrong",
  "primary",
  "primaryHover",
  "secondary",
  "info",
  "success",
  "warning",
  "danger",
  "roomAvailable",
  "roomHeld",
  "roomOccupied",
  "focusRing",
] as const;

describe("semantic design tokens", () => {
  it.each(["cloudLight", "warmHorizonSunset", "midnightStayDark"])(
    "%s contains the complete semantic color contract",
    (themeName) => {
      const theme = tokens.themes[themeName];
      expect(theme).toBeDefined();
      for (const token of requiredThemeTokens) {
        expect(theme[token], `${themeName}.${token}`).toMatch(/^#[0-9A-F]{6}$/);
      }
    },
  );

  it("keeps the permanent brand palette unchanged", () => {
    expect(tokens.brand).toEqual({
      coreBlue: "#0A3DFF",
      brightBlue: "#007BFF",
      cyan: "#00E5FF",
      teal: "#00FFC6",
      deepNavy: "#081026",
      warmCoral: "#FF9B66",
      softPeach: "#FFE3D2",
    });
  });

  it("commits generated CSS for every theme", () => {
    const cssPath = resolve(root, "packages/ui/src/styles/tokens.css");
    expect(existsSync(cssPath)).toBe(true);
    const css = readFileSync(cssPath, "utf8");
    for (const selector of [
      ':root,\n[data-theme="cloud-light"]',
      '[data-theme="warm-horizon-sunset"]',
      '[data-theme="midnight-stay-dark"]',
    ]) {
      expect(css).toContain(selector);
    }
    for (const token of requiredThemeTokens) {
      const variable = token.replace(
        /[A-Z]/g,
        (letter) => `-${letter.toLowerCase()}`,
      );
      expect(css).toContain(`--${variable}:`);
    }
    expect(css.endsWith("\n")).toBe(true);
    expect(css).not.toContain("\r\n");
  });
});
