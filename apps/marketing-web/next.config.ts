import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  devIndicators: false,
  reactStrictMode: true,
  transpilePackages: ["@stayza/brand", "@stayza/i18n", "@stayza/ui"],
};

export default nextConfig;
