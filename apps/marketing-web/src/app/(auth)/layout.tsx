import type { Metadata } from "next";
import type { ReactNode } from "react";

import { PRIVATE_ROUTE_ROBOTS } from "../../lib/site-metadata";

export const metadata: Metadata = {
  robots: PRIVATE_ROUTE_ROBOTS,
};

export default function AccountUtilityLayout({
  children,
}: {
  children: ReactNode;
}) {
  return children;
}
