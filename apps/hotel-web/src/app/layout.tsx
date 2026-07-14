import type { Metadata } from "next";
import type { ReactNode } from "react";

import { ThemeProvider } from "@stayza/ui";

import "./globals.css";
import "@stayza/ui/styles/tokens.css";
import "@stayza/ui/styles/shell.css";

export const metadata: Metadata = {
  title: "StayZa Hotel",
  description: "A calm, local-first hotel workspace shell for StayZa.",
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
