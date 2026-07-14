import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  reactStrictMode: true,
  transpilePackages: ["@stayza/brand", "@stayza/i18n", "@stayza/ui"],
};

export default nextConfig;
