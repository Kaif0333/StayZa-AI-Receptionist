import { existsSync } from "node:fs";
import { resolve } from "node:path";

import { describe, expect, it } from "vitest";

import {
  CANONICAL_SITE_ORIGIN,
  SOCIAL_PREVIEW_IMAGE,
  createPublicMetadata,
  createPublicRobotsRoute,
  createSiteStructuredData,
  isPublicIndexingEnabled,
  serializeStructuredData,
} from "./site-metadata";

const productionEnvironment = {
  NODE_ENV: "production",
  NEXT_PUBLIC_STAYZA_MARKETING_URL: CANONICAL_SITE_ORIGIN,
  STAYZA_PUBLIC_INDEXING_ENABLED: "true",
} as const;

describe("public-site metadata", () => {
  it("requires an explicit opt-in on the canonical production origin before indexing", () => {
    expect(isPublicIndexingEnabled(productionEnvironment)).toBe(true);
    expect(
      isPublicIndexingEnabled({
        ...productionEnvironment,
        NODE_ENV: "development",
      }),
    ).toBe(false);
    expect(
      isPublicIndexingEnabled({
        ...productionEnvironment,
        NEXT_PUBLIC_STAYZA_MARKETING_URL: "https://preview.stayza.ai",
      }),
    ).toBe(false);
    expect(
      isPublicIndexingEnabled({
        ...productionEnvironment,
        STAYZA_PUBLIC_INDEXING_ENABLED: "false",
      }),
    ).toBe(false);
  });

  it("publishes a canonical URL and matching social metadata", () => {
    const metadata = createPublicMetadata(
      {
        title: "Product | StayZa AI Front Desk",
        description: "A factual StayZa product overview.",
        path: "/product",
      },
      productionEnvironment,
    );

    expect(metadata.alternates).toEqual({ canonical: "/product" });
    expect(metadata.openGraph).toMatchObject({
      description: "A factual StayZa product overview.",
      title: "Product | StayZa AI Front Desk",
      url: "/product",
    });
    expect(metadata.twitter).toMatchObject({
      card: "summary_large_image",
      description: "A factual StayZa product overview.",
      title: "Product | StayZa AI Front Desk",
    });
    expect(metadata.robots).toMatchObject({ index: true, follow: true });
  });

  it("references a real repository-local social preview asset", () => {
    const assetPath = resolve(
      process.cwd(),
      "public",
      SOCIAL_PREVIEW_IMAGE.path.slice(1),
    );

    expect(existsSync(assetPath)).toBe(true);
    expect(SOCIAL_PREVIEW_IMAGE).toMatchObject({
      height: 941,
      type: "image/png",
      width: 1672,
    });
  });

  it("blocks crawling in every non-production or non-opted-in environment", () => {
    expect(
      createPublicRobotsRoute({
        NODE_ENV: "production",
        NEXT_PUBLIC_STAYZA_MARKETING_URL: CANONICAL_SITE_ORIGIN,
      }),
    ).toEqual({ rules: { userAgent: "*", disallow: "/" } });
  });

  it("allows only the public surface after the explicit production release gate", () => {
    expect(createPublicRobotsRoute(productionEnvironment)).toMatchObject({
      host: CANONICAL_SITE_ORIGIN,
      rules: {
        allow: "/",
        disallow: expect.arrayContaining([
          "/api/",
          "/login",
          "/register",
          "/theme-preview",
        ]),
        userAgent: "*",
      },
      sitemap: `${CANONICAL_SITE_ORIGIN}/sitemap.xml`,
    });
  });

  it("emits minimal, truthful WebSite and Organization structured data", () => {
    const structuredData = createSiteStructuredData();
    const serialized = serializeStructuredData(structuredData);

    expect(structuredData).toMatchObject({
      "@context": "https://schema.org",
      "@graph": [
        {
          "@type": "WebSite",
          name: "StayZa",
          url: `${CANONICAL_SITE_ORIGIN}/`,
        },
        {
          "@type": "Organization",
          name: "StayZa",
          url: `${CANONICAL_SITE_ORIGIN}/`,
        },
      ],
    });
    expect(serialized).not.toMatch(
      /aggregateRating|award|customer|offer|review|certification|ratingValue/,
    );
    expect(serializeStructuredData({ value: "</script>" })).not.toContain(
      "</script>",
    );
  });
});
