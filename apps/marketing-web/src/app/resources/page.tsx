import Link from "next/link";
import {
  BookOpenCheck,
  CircleHelp,
  FileText,
  FlaskConical,
  ShieldCheck,
  WalletCards,
} from "lucide-react";

import {
  PublicPage,
  SectionHeading,
} from "../../components/public-site/page-shell";
import { PublicSiteLayout } from "../../components/public-site/site-layout";
import { createPublicMetadata } from "../../lib/site-metadata";

export const metadata = createPublicMetadata({
  title: "Resources | StayZa",
  description:
    "Factual guides to StayZa's product, synthetic demo, pricing hypotheses, pilot path, and control model.",
  path: "/resources",
});

const resources = [
  {
    Icon: BookOpenCheck,
    title: "Product guide",
    description:
      "Understand the intended AI front-desk workflow and the responsibilities StayZa does not automate.",
    href: "/product",
    note: "Product under development",
  },
  {
    Icon: FlaskConical,
    title: "Synthetic demonstration",
    description:
      "Walk through a fictional enquiry without contacting a provider, guest, hotel, or payment system.",
    href: "/demo",
    note: "No live state",
  },
  {
    Icon: WalletCards,
    title: "Pricing hypotheses",
    description:
      "Review the unchanged configurable plan, usage, room, staff, concurrency, and overage assumptions.",
    href: "/pricing",
    note: "No checkout or activation",
  },
  {
    Icon: ShieldCheck,
    title: "Security model",
    description:
      "Read the required tenant, access, audit, payment, provider, data, and recovery boundaries.",
    href: "/security",
    note: "No certification claim",
  },
  {
    Icon: FileText,
    title: "Founding Hotel path",
    description:
      "Review the candidate property fit, early disqualifiers, discovery work, and pilot gates.",
    href: "/founding-hotels",
    note: "Application does not imply acceptance",
  },
  {
    Icon: CircleHelp,
    title: "Questions and help",
    description:
      "Find straight answers, public assistance, or the separate sign-in route for authorised hotel users.",
    href: "/faq",
    note: "Public, no login required",
  },
] as const;

export default function ResourcesPage() {
  return (
    <PublicSiteLayout>
      <PublicPage
        visualVariant="resources"
        eyebrow="Public learning centre"
        title="Understand the product before sharing information."
        description="These concise resources explain the intended experience, current limitations, commercial hypotheses, and gates without turning unfinished work into a claim."
        actions={[
          { href: "/demo", label: "Explore the demo" },
          { href: "/faq", label: "Read the FAQ", variant: "secondary" },
        ]}
      >
        <section className="marketing-section">
          <div className="marketing-container">
            <SectionHeading
              eyebrow="Browse by decision"
              title="Factual starting points for hotel teams"
            />
            <div className="marketing-feature-grid">
              {resources.map(({ Icon, ...resource }) => (
                <Link
                  className="marketing-feature-card marketing-feature-card--link"
                  href={resource.href}
                  key={resource.href}
                >
                  <span className="marketing-feature-card__icon">
                    <Icon aria-hidden="true" size={24} />
                  </span>
                  <h3>{resource.title}</h3>
                  <p>{resource.description}</p>
                  <span className="marketing-feature-card__note">
                    {resource.note}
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
