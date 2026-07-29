import { readFileSync, statSync } from "node:fs";
import path from "node:path";
import { describe, expect, it } from "vitest";

const editorialAssets = [
  {
    file: "product/stayza-synthetic-operations-workspace-v2.png",
    height: 1846,
    width: 2560,
  },
  {
    file: "solutions/india-hospitality-contexts-desktop-v2.png",
    height: 788,
    width: 1995,
  },
  {
    file: "solutions/india-hospitality-contexts-mobile-v2.png",
    height: 1086,
    width: 1448,
  },
  {
    file: "pricing/verified-commercial-review-v2.png",
    height: 992,
    width: 1586,
  },
  {
    file: "resources/hotel-operations-learning-v2.png",
    height: 992,
    width: 1586,
  },
  {
    file: "company/india-hotel-field-discovery-v2.png",
    height: 1001,
    width: 1572,
  },
] as const;

describe("route-specific editorial image delivery", () => {
  for (const asset of editorialAssets) {
    it(`${asset.file} retains a sharp intrinsic source`, () => {
      const assetPath = path.resolve("public/images/marketing", asset.file);
      const png = readFileSync(assetPath);

      expect(png.subarray(1, 4).toString("ascii")).toBe("PNG");
      expect(png.readUInt32BE(16)).toBe(asset.width);
      expect(png.readUInt32BE(20)).toBe(asset.height);
      expect(statSync(assetPath).size).toBeGreaterThan(400_000);
    });
  }
});
