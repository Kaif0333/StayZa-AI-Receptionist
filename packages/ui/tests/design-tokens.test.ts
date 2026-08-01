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
  "ambientAccent",
  "ambientSoft",
] as const;

function rgbDistance(first: string, second: string): number {
  const channels = (value: string) =>
    [value.slice(1, 3), value.slice(3, 5), value.slice(5, 7)].map((channel) =>
      Number.parseInt(channel, 16),
    );
  const firstChannels = channels(first);
  const secondChannels = channels(second);
  return firstChannels.reduce(
    (distance, channel, index) =>
      distance + Math.abs(channel - (secondChannels[index] ?? channel)),
    0,
  );
}

function relativeLuminance(value: string): number {
  const channels = [value.slice(1, 3), value.slice(3, 5), value.slice(5, 7)]
    .map((channel) => Number.parseInt(channel, 16) / 255)
    .map((channel) =>
      channel <= 0.03928 ? channel / 12.92 : ((channel + 0.055) / 1.055) ** 2.4,
    );
  return (
    0.2126 * (channels[0] ?? 0) +
    0.7152 * (channels[1] ?? 0) +
    0.0722 * (channels[2] ?? 0)
  );
}

function contrastRatio(first: string, second: string): number {
  const lighter = Math.max(relativeLuminance(first), relativeLuminance(second));
  const darker = Math.min(relativeLuminance(first), relativeLuminance(second));
  return (lighter + 0.05) / (darker + 0.05);
}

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

  it("keeps Warm Horizon Sunset visibly distinct from Cloud Light", () => {
    const light = tokens.themes.cloudLight;
    const sunset = tokens.themes.warmHorizonSunset;

    expect(rgbDistance(light.page, sunset.page)).toBeGreaterThanOrEqual(36);
    expect(
      rgbDistance(light.pageSecondary, sunset.pageSecondary),
    ).toBeGreaterThanOrEqual(48);
    expect(sunset.ambientAccent).toBe("#E56A3A");
    expect(sunset.ambientSoft).toBe("#FFDCC9");
    expect(
      contrastRatio(sunset.textPrimary, sunset.page),
    ).toBeGreaterThanOrEqual(4.5);
    expect(
      contrastRatio(sunset.textSecondary, sunset.page),
    ).toBeGreaterThanOrEqual(4.5);
    expect(contrastRatio(sunset.textMuted, sunset.page)).toBeGreaterThanOrEqual(
      4.5,
    );
    expect(contrastRatio("#FFFFFF", sunset.primary)).toBeGreaterThanOrEqual(
      4.5,
    );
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
