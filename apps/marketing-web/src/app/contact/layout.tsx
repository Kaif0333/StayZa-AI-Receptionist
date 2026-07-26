import type { ReactNode } from "react";

import { createPublicMetadata } from "../../lib/site-metadata";

export const metadata = createPublicMetadata({
  title: "Contact | StayZa",
  description:
    "Contact StayZa about a high-level business or Founding Hotel enquiry without sharing guest or hotel-operational data.",
  path: "/contact",
});

export default function ContactLayout({ children }: { children: ReactNode }) {
  return children;
}
