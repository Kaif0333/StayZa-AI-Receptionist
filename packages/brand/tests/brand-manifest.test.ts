import { createHash } from "node:crypto";
import { existsSync, readFileSync, statSync } from "node:fs";
import { dirname, resolve } from "node:path";
import { fileURLToPath } from "node:url";

import { describe, expect, it } from "vitest";

interface BrandAsset {
  path: string;
  present: boolean;
  size_bytes: number;
  sha256: string;
}

interface BrandManifest {
  assets: BrandAsset[];
}

const packageRoot = resolve(dirname(fileURLToPath(import.meta.url)), "..");
const manifest = JSON.parse(
  readFileSync(resolve(packageRoot, "manifest.json"), "utf8"),
) as BrandManifest;

describe("StayZa brand manifest", () => {
  it("preserves every received original byte-for-byte", () => {
    const present = manifest.assets.filter((asset) => asset.present);
    expect(present).toHaveLength(9);

    for (const asset of present) {
      const assetPath = resolve(packageRoot, asset.path);
      expect(existsSync(assetPath), asset.path).toBe(true);
      expect(statSync(assetPath).size, asset.path).toBe(asset.size_bytes);
      const digest = createHash("sha256")
        .update(readFileSync(assetPath))
        .digest("hex");
      expect(digest, asset.path).toBe(asset.sha256);
    }
  });

  it("does not claim unavailable approved derivatives", () => {
    const unavailable = manifest.assets.filter((asset) => !asset.present);
    expect(unavailable).toHaveLength(5);

    for (const asset of unavailable) {
      expect(existsSync(resolve(packageRoot, asset.path)), asset.path).toBe(
        false,
      );
    }
  });

  it("exports only approved present originals", () => {
    const sourcePath = resolve(packageRoot, "src/assets.ts");
    expect(existsSync(sourcePath)).toBe(true);
    const source = readFileSync(sourcePath, "utf8");
    for (const filename of [
      "StayZa Logo lockup.jpg",
      "Stayza white Lockup.jpg",
      "StayZa App icon.jpg",
      "StayZa Profile.jpg",
    ]) {
      expect(source).toContain(`source/drive-originals/${filename}`);
    }
    expect(source).not.toContain("derived/");
  });
});
