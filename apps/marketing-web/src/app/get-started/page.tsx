import Link from "next/link";
import { Building2, FlaskConical, LogIn, MessagesSquare } from "lucide-react";

import {
  PublicPage,
  SectionHeading,
} from "../../components/public-site/page-shell";
import { PublicSiteLayout } from "../../components/public-site/site-layout";
import { createPublicMetadata } from "../../lib/site-metadata";

export const metadata = createPublicMetadata({
  title: "Get Started | StayZa",
  description:
    "Choose the truthful StayZa path for product education, Founding Hotel discovery, business contact, or existing hotel sign-in.",
  path: "/get-started",
});

const paths = [
  {
    Icon: FlaskConical,
    title: "Explore the product",
    description:
      "Use a deterministic fictional journey to understand the intended experience and authority boundaries.",
    note: "No live call, provider, hotel, guest, payment, or booking",
    href: "/demo",
  },
  {
    Icon: Building2,
    title: "Review founding-hotel fit",
    description:
      "Check the candidate property signals, early disqualifiers, discovery work, and pilot gates.",
    note: "Discovery does not imply acceptance",
    href: "/founding-hotels",
  },
  {
    Icon: MessagesSquare,
    title: "Start a business conversation",
    description:
      "Use the verified public channel for a minimal high-level hotel business enquiry.",
    note: "Do not share guest or hotel-operational data",
    href: "/contact",
  },
  {
    Icon: LogIn,
    title: "Existing hotel sign-in",
    description:
      "Authorised hotel users can continue to the separate authenticated application boundary.",
    note: "Public product content never requires an account",
    href: "/login",
  },
] as const;

export default function GetStartedPage() {
  return (
    <PublicSiteLayout>
      <PublicPage
        visualVariant="get-started"
        eyebrow="Choose your next step"
        title="Start at the boundary that matches your need."
        description="StayZa keeps public education, business discovery, and authenticated hotel operations separate so visitors do not have to create an account to understand the product."
      >
        <section className="marketing-section">
          <div className="marketing-container">
            <SectionHeading
              align="center"
              eyebrow="Four clear paths"
              title="No forced sign-up and no implied activation"
            />
            <div className="marketing-feature-grid marketing-feature-grid--two">
              {paths.map(({ Icon, ...path }) => (
                <Link
                  className="marketing-feature-card marketing-feature-card--link"
                  href={path.href}
                  key={path.href}
                >
                  <span className="marketing-feature-card__icon">
                    <Icon aria-hidden="true" size={24} />
                  </span>
                  <h3>{path.title}</h3>
                  <p>{path.description}</p>
                  <span className="marketing-feature-card__note">
                    {path.note}
                  </span>
                </Link>
              ))}
            </div>
          </div>
        </section>
      </PublicPage>
    </PublicSiteLayout>
  );
}
