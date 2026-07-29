import type { MetadataRoute } from "next";

import { solutions } from "../content/site-content";
import { CANONICAL_SITE_ORIGIN } from "../lib/site-metadata";

const publicRoutes = [
  "/",
  "/product",
  "/features",
  "/solutions",
  ...solutions.map(({ href }) => href),
  "/how-it-works",
  "/pricing",
  "/demo",
  "/company",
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

export default function sitemap(): MetadataRoute.Sitemap {
  return publicRoutes.map((path) => ({
    url: new URL(path, CANONICAL_SITE_ORIGIN).toString(),
    changeFrequency: path === "/" ? "weekly" : "monthly",
    priority: path === "/" ? 1 : 0.7,
  }));
}
