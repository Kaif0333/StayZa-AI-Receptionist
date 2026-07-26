import type { MetadataRoute } from "next";

import { appIcon } from "@stayza/brand";

export default function manifest(): MetadataRoute.Manifest {
  return {
    name: "StayZa AI Front Desk for Hotels",
    short_name: "StayZa",
    description:
      "StayZa is an India-first hospitality AI Front Desk product under development.",
    start_url: "/",
    scope: "/",
    display: "browser",
    background_color: "rgb(248 250 255)",
    theme_color: "rgb(10 61 255)",
    categories: ["business", "productivity", "travel"],
    lang: "en-IN",
    icons: [
      {
        src: appIcon.src,
        sizes: `${appIcon.width}x${appIcon.height}`,
        type: "image/jpeg",
        purpose: "any",
      },
    ],
    prefer_related_applications: false,
  };
}
