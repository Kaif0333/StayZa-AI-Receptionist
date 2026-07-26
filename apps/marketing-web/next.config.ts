import type { NextConfig } from "next";

import { createSecurityHeaders } from "./src/lib/security-headers";

const nextConfig: NextConfig = {
  devIndicators: false,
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
