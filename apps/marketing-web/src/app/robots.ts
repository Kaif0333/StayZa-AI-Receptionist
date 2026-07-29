import type { MetadataRoute } from "next";

import { createPublicRobotsRoute } from "../lib/site-metadata";

export default function robots(): MetadataRoute.Robots {
  return createPublicRobotsRoute();
}
