import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  devIndicators: false,
  distDir: process.env.NODE_ENV === "development" ? ".next-dev" : ".next",
  reactStrictMode: true,
  transpilePackages: ["@stayza/brand", "@stayza/i18n", "@stayza/ui"],
};

export default nextConfig;
