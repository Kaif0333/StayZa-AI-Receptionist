import { readFileSync } from "node:fs";
import path from "node:path";
import { describe, expect, it } from "vitest";

describe("Next.js development/build cache isolation", () => {
  it.each(["marketing-web", "hotel-web", "admin-web"])(
    "keeps %s development output separate from production builds",
    (appName) => {
      const configDirectory = path.resolve(process.cwd(), "..", appName);
      const config = readFileSync(
        path.join(configDirectory, "next.config.ts"),
        "utf8",
      );
      const typeScriptConfig = JSON.parse(
        readFileSync(path.join(configDirectory, "tsconfig.json"), "utf8"),
      ) as { exclude?: string[] };
      const eslintConfig = readFileSync(
        path.join(configDirectory, "eslint.config.mjs"),
        "utf8",
      );

      expect(config).toMatch(
        /distDir:\s*process\.env\.NODE_ENV\s*===\s*"development"\s*\?\s*"\.next-dev"\s*:\s*"\.next"/,
      );
      expect(typeScriptConfig.exclude).toEqual(
        expect.arrayContaining([".next/dev", ".next-dev/dev"]),
      );
      expect(eslintConfig).toContain('".next-dev/**"');
    },
  );
});
