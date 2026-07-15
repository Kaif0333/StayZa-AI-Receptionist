import type { Metadata } from "next";
import type { ReactNode } from "react";

import { ThemeProvider } from "@stayza/ui";

import "./globals.css";
import "@stayza/ui/styles/tokens.css";
import "@stayza/ui/styles/shell.css";
import "@stayza/ui/styles/foundation.css";

export const metadata: Metadata = {
  title: "StayZa | AI Receptionist for Hospitality",
  description:
    "StayZa helps hospitality teams answer calls and continue guest journeys.",
};

export default function RootLayout({
  children,
}: Readonly<{ children: ReactNode }>) {
  return (
    <html lang="en-IN" suppressHydrationWarning>
      <body>
        <ThemeProvider>{children}</ThemeProvider>
      </body>
    </html>
  );
}
