import type { Metadata, MetadataRoute } from "next";

import { appIcon } from "@stayza/brand";

export const CANONICAL_SITE_ORIGIN = "https://stayza.ai";

export const SOCIAL_PREVIEW_IMAGE = {
  path: "/images/marketing/stayza-resort-assistant-hero-v1.png",
  width: 1672,
  height: 941,
  type: "image/png",
  alt: "StayZa product illustration beside an Indian resort at sunset",
} as const;

const SITE_NAME = "StayZa";
const SITE_LOCALE = "en_IN";
const SITE_LANGUAGE = "en-IN";
const SITE_DESCRIPTION =
  "Explore StayZa's hospitality-specific AI front-desk vision, synthetic product demo, launch hypotheses, and Founding Hotel discovery path.";

const PRIVATE_CRAWLER_PATHS = [
  "/api/",
  "/forgot-password",
  "/login",
  "/register",
  "/reset-password",
  "/theme-preview",
  "/verify",
] as const;

export interface SiteEnvironment {
  readonly NODE_ENV?: string;
  readonly NEXT_PUBLIC_STAYZA_MARKETING_URL?: string;
  readonly STAYZA_PUBLIC_INDEXING_ENABLED?: string;
}

export interface PublicMetadataInput {
  readonly title: string;
  readonly description: string;
  readonly path: `/${string}` | "/";
}

function isCanonicalMarketingUrl(value: string | undefined): boolean {
  if (!value) {
    return false;
  }

  try {
    const configuredUrl = new URL(value);
    const hasRootPath = configuredUrl.pathname === "/";

    return (
      configuredUrl.origin === CANONICAL_SITE_ORIGIN &&
      hasRootPath &&
      configuredUrl.search === "" &&
      configuredUrl.hash === ""
    );
  } catch {
    return false;
  }
}

export function isPublicIndexingEnabled(
  environment: SiteEnvironment = process.env,
): boolean {
  return (
    environment.NODE_ENV === "production" &&
    environment.STAYZA_PUBLIC_INDEXING_ENABLED === "true" &&
    isCanonicalMarketingUrl(environment.NEXT_PUBLIC_STAYZA_MARKETING_URL)
  );
}

export function createPublicRobotsMetadata(
  environment: SiteEnvironment = process.env,
): NonNullable<Metadata["robots"]> {
  if (!isPublicIndexingEnabled(environment)) {
    return {
      index: false,
      follow: false,
      noarchive: true,
      nocache: true,
      noimageindex: true,
      nosnippet: true,
    };
  }

  return {
    index: true,
    follow: true,
    noarchive: false,
    noimageindex: false,
  };
}

export const PRIVATE_ROUTE_ROBOTS: NonNullable<Metadata["robots"]> = {
  index: false,
  follow: false,
  noarchive: true,
  nocache: true,
  noimageindex: true,
  nosnippet: true,
};

function createSocialImage() {
  return {
    url: SOCIAL_PREVIEW_IMAGE.path,
    width: SOCIAL_PREVIEW_IMAGE.width,
    height: SOCIAL_PREVIEW_IMAGE.height,
    type: SOCIAL_PREVIEW_IMAGE.type,
    alt: SOCIAL_PREVIEW_IMAGE.alt,
  };
}

export function createPublicMetadata(
  input: PublicMetadataInput,
  environment: SiteEnvironment = process.env,
): Metadata {
  const socialImage = createSocialImage();

  return {
    title: input.title,
    description: input.description,
    alternates: { canonical: input.path },
    openGraph: {
      type: "website",
      locale: SITE_LOCALE,
      siteName: SITE_NAME,
      title: input.title,
      description: input.description,
      url: input.path,
      images: [socialImage],
    },
    twitter: {
      card: "summary_large_image",
      title: input.title,
      description: input.description,
      images: [
        {
          url: socialImage.url,
          alt: socialImage.alt,
        },
      ],
    },
    robots: createPublicRobotsMetadata(environment),
  };
}

export function createRootMetadata(
  environment: SiteEnvironment = process.env,
): Metadata {
  const title = "StayZa | A careful AI front desk for Indian hotels";
  const iconSize = `${appIcon.width}x${appIcon.height}`;
  const socialImage = createSocialImage();

  return {
    metadataBase: new URL(CANONICAL_SITE_ORIGIN),
    title,
    description: SITE_DESCRIPTION,
    applicationName: SITE_NAME,
    category: "Hospitality software",
    creator: SITE_NAME,
    publisher: SITE_NAME,
    manifest: "/manifest.webmanifest",
    formatDetection: {
      address: false,
      email: false,
      telephone: false,
    },
    icons: {
      icon: [
        {
          url: appIcon.src,
          type: "image/jpeg",
          sizes: iconSize,
        },
      ],
      shortcut: [{ url: appIcon.src, type: "image/jpeg" }],
      apple: [
        {
          url: appIcon.src,
          type: "image/jpeg",
          sizes: iconSize,
        },
      ],
    },
    openGraph: {
      type: "website",
      locale: SITE_LOCALE,
      siteName: SITE_NAME,
      title,
      description: SITE_DESCRIPTION,
      url: "/",
      images: [socialImage],
    },
    twitter: {
      card: "summary_large_image",
      title,
      description: SITE_DESCRIPTION,
      images: [
        {
          url: socialImage.url,
          alt: socialImage.alt,
        },
      ],
    },
    robots: createPublicRobotsMetadata(environment),
  };
}

export function createPrivateRouteMetadata(
  title: string,
  description?: string,
): Metadata {
  return {
    title,
    description,
    robots: PRIVATE_ROUTE_ROBOTS,
  };
}

export function createPublicRobotsRoute(
  environment: SiteEnvironment = process.env,
): MetadataRoute.Robots {
  if (!isPublicIndexingEnabled(environment)) {
    return { rules: { userAgent: "*", disallow: "/" } };
  }

  return {
    rules: {
      userAgent: "*",
      allow: "/",
      disallow: [...PRIVATE_CRAWLER_PATHS],
    },
    sitemap: `${CANONICAL_SITE_ORIGIN}/sitemap.xml`,
    host: CANONICAL_SITE_ORIGIN,
  };
}

export function createSiteStructuredData() {
  const homeUrl = `${CANONICAL_SITE_ORIGIN}/`;
  const organizationId = `${CANONICAL_SITE_ORIGIN}/#organization`;
  const websiteId = `${CANONICAL_SITE_ORIGIN}/#website`;
  const logoUrl = new URL(appIcon.src, CANONICAL_SITE_ORIGIN).toString();

  return {
    "@context": "https://schema.org",
    "@graph": [
      {
        "@type": "WebSite",
        "@id": websiteId,
        url: homeUrl,
        name: SITE_NAME,
        description: SITE_DESCRIPTION,
        inLanguage: SITE_LANGUAGE,
        publisher: { "@id": organizationId },
      },
      {
        "@type": "Organization",
        "@id": organizationId,
        url: homeUrl,
        name: SITE_NAME,
        description:
          "StayZa is building a hospitality-specific AI Front Desk product for Indian hotels.",
        logo: {
          "@type": "ImageObject",
          url: logoUrl,
          width: appIcon.width,
          height: appIcon.height,
        },
      },
    ],
  } as const;
}

export function serializeStructuredData(value: unknown): string {
  return JSON.stringify(value)
    .replace(/</g, "\\u003c")
    .replace(/\u2028/g, "\\u2028")
    .replace(/\u2029/g, "\\u2029");
}
