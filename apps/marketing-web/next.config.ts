import type { NextConfig } from "next";

import { createSecurityHeaders } from "./src/lib/security-headers";

const nextConfig: NextConfig = {
  devIndicators: false,
  distDir: process.env.NODE_ENV === "development" ? ".next-dev" : ".next",
  images: {
    qualities: [75, 90],
  },
  reactStrictMode: true,
  transpilePackages: ["@stayza/brand", "@stayza/i18n", "@stayza/ui"],
  async headers() {
    return [
      {
        source: "/:path*",
        headers: createSecurityHeaders(process.env),
      },
    ];
  },
};

export default nextConfig;
