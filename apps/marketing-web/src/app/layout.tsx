import type { Metadata, Viewport } from "next";
import type { ReactNode } from "react";

import { ThemeProvider } from "@stayza/ui/theme/provider";

import {
  createRootMetadata,
  createSiteStructuredData,
  serializeStructuredData,
} from "../lib/site-metadata";

import "@fontsource-variable/inter/wght.css";
import "@fontsource-variable/manrope/wght.css";
import "@stayza/ui/styles/tokens.css";
import "@stayza/ui/styles/shell.css";
import "@stayza/ui/styles/foundation.css";
import "./globals.css";
import "./vision-board.css";
import "./motion.css";

export const metadata: Metadata = createRootMetadata();

export const viewport: Viewport = {
  width: "device-width",
  initialScale: 1,
  colorScheme: "light dark",
  themeColor: [
    { media: "(prefers-color-scheme: light)", color: "rgb(248 250 255)" },
    { media: "(prefers-color-scheme: dark)", color: "rgb(7 16 31)" },
  ],
};

export default function RootLayout({
  children,
}: Readonly<{ children: ReactNode }>) {
  const structuredData = serializeStructuredData(createSiteStructuredData());

  return (
    <html data-scroll-behavior="smooth" lang="en-IN" suppressHydrationWarning>
      <body>
        <script
          dangerouslySetInnerHTML={{ __html: structuredData }}
          type="application/ld+json"
        />
        <ThemeProvider>{children}</ThemeProvider>
      </body>
    </html>
  );
}
