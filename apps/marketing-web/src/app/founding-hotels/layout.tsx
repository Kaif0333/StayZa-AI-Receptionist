import type { ReactNode } from "react";

import { createPublicMetadata } from "../../lib/site-metadata";

export const metadata = createPublicMetadata({
  title: "Founding Hotels | StayZa",
  description:
    "Review StayZa's evidence-led Founding Hotel discovery criteria and supervised pilot gates.",
  path: "/founding-hotels",
});

export default function FoundingHotelsLayout({
  children,
}: {
  children: ReactNode;
}) {
  return children;
}
