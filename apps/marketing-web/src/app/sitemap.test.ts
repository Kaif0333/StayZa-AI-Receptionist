import { describe, expect, it } from "vitest";

import { CANONICAL_SITE_ORIGIN } from "../lib/site-metadata";
import sitemap from "./sitemap";

describe("public sitemap", () => {
  it("includes the factual Company route exactly once", () => {
    const companyUrl = new URL("/company", CANONICAL_SITE_ORIGIN).toString();
    const companyEntries = sitemap().filter(({ url }) => url === companyUrl);

    expect(companyEntries).toHaveLength(1);
  });
});
