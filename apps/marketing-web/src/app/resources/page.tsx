import Link from "next/link";
import {
  BookOpenCheck,
  CircleHelp,
  ClipboardCheck,
  FileText,
  FlaskConical,
  Hotel,
  Route,
  ShieldCheck,
  WalletCards,
} from "lucide-react";

import {
  CtaBand,
  EditorialStory,
  FeatureCard,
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
        <EditorialStory
          action={{
            href: "#resource-library",
            label: "Browse the resource library",
            variant: "secondary",
          }}
          caption="Generated campaign artwork illustrating careful hotel-operations learning; not a StayZa employee, customer, approved manual, or live product screen."
          description="Start with the decision in front of you: understand the product, inspect the safeguards, test the synthetic journey, or prepare for a responsible discovery conversation."
          eyebrow="Useful before persuasive"
          imageAlt="An Indian hotel operations lead reviewing practical guides and a tablet at a quiet planning table"
          imageHeight={992}
          imagePosition="50% center"
          imageSrc="/images/marketing/resources/hotel-operations-learning-v2.png"
          imageWidth={1586}
          mediaSide="end"
          points={[
            "Every guide identifies what is current, hypothetical, or still gated.",
            "Synthetic examples stay separate from live hotel and guest data.",
            "Commercial, security, and product questions have distinct paths.",
          ]}
          title="Find the next answer without digging through a sales pitch."
          tone="info"
        />

        <section className="marketing-section">
          <div className="marketing-container" id="resource-library">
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

        <section className="marketing-section marketing-section--soft">
          <div className="marketing-container">
            <SectionHeading
              align="center"
              description="Choose the shortest evidence path for where you are now. Each route stays public and avoids requiring an account."
              eyebrow="Suggested reading paths"
              title="Three ways to move from curiosity to a sound decision"
            />
            <div className="marketing-feature-grid">
              <FeatureCard
                description="Begin with the product model, then follow the complete workflow and try the deterministic synthetic demonstration."
                href="/product"
                Icon={Route}
                note="Best for understanding the experience."
                title="Evaluate the product"
                visualVariant="workflow"
              />
              <FeatureCard
                description="Review candidate fit, early disqualifiers, pilot gates, and the property information needed for discovery."
                href="/founding-hotels"
                Icon={Hotel}
                note="Best for an owner or hotel operator."
                title="Prepare a property"
                visualVariant="property"
              />
              <FeatureCard
                description="Read the security, privacy, terms, pricing, and public FAQ before sharing business information."
                href="/security"
                Icon={ClipboardCheck}
                note="Best for risk and commercial review."
                title="Review trust and scope"
                visualVariant="safe"
              />
            </div>
          </div>
        </section>

        <CtaBand
          description="The public demonstration is fictional and deterministic, so you can inspect the intended flow without creating an account or touching a live provider."
          eyebrow="Start with the experience"
          primary={{ href: "/demo", label: "Explore the synthetic demo" }}
          secondary={{ href: "/faq", label: "Read common questions" }}
          title="See the workflow, then decide what to read next"
        />
      </PublicPage>
    </PublicSiteLayout>
  );
}
