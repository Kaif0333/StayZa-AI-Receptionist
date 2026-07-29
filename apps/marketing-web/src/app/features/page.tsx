import Link from "next/link";
import {
  ArrowRight,
  BedDouble,
  Headphones,
  LayoutDashboard,
  MessageCircleMore,
  ReceiptIndianRupee,
  ShieldCheck,
  UserRoundCheck,
} from "lucide-react";

import {
  CtaBand,
  Disclosure,
  FeatureCard,
  PublicPage,
  SectionHeading,
} from "../../components/public-site/page-shell";
import { PublicSiteLayout } from "../../components/public-site/site-layout";
import { featureGroups } from "../../content/site-content";
import { hasPublicConversationChannel } from "../../features/leads/lead-intake-config";
import { createPublicMetadata } from "../../lib/site-metadata";

export const metadata = createPublicMetadata({
  title: "Features | StayZa",
  description:
    "Review StayZa's intended AI Front Desk capabilities together with their deterministic and human-control boundaries.",
  path: "/features",
});

const featureIcons = [
  Headphones,
  BedDouble,
  MessageCircleMore,
  ReceiptIndianRupee,
  LayoutDashboard,
  UserRoundCheck,
] as const;

export default function FeaturesPage() {
  const conversationAvailable = hasPublicConversationChannel();

  return (
    <PublicSiteLayout>
      <PublicPage
        visualVariant="features"
        actions={[
          { href: "/demo", label: "See the synthetic journey" },
          {
            href: "/contact",
            label: conversationAvailable
              ? "Discuss a property"
              : "Check contact availability",
            variant: "secondary",
          },
        ]}
        aside={
          <Disclosure>
            Capabilities shown here describe the intended product design. They
            do not imply an enabled provider, production language, customer
            deployment, or live hotel workflow.
          </Disclosure>
        }
        description="Explore the product as a set of focused capabilities. Every feature is paired with the source of truth, permission check, or human recovery path it depends on."
        eyebrow="Capabilities with boundaries"
        title="Helpful automation designed around hotel control"
      >
        <section className="marketing-section">
          <div className="marketing-container">
            <SectionHeading
              align="center"
              description="These capabilities share one rule: the AI can communicate, but it cannot invent commercial or operational facts."
              eyebrow="Front Desk capability set"
              title="What StayZa is intended to help with"
            />
            <div className="marketing-feature-grid">
              {featureGroups.map((feature, index) => (
                <FeatureCard
                  description={feature.summary}
                  Icon={featureIcons[index] ?? ShieldCheck}
                  key={feature.id}
                  note={feature.boundary}
                  title={feature.title}
                />
              ))}
            </div>
          </div>
        </section>

        <section className="marketing-section marketing-section--soft">
          <div className="marketing-container">
            <SectionHeading
              description="The detail below separates the useful experience from the safety condition that must remain true."
              eyebrow="Feature detail"
              title="Designed behaviour and explicit limits"
            />
            <div className="marketing-content-grid">
              {featureGroups.map((feature) => (
                <article className="marketing-content-card" key={feature.id}>
                  <p className="marketing-eyebrow">{feature.eyebrow}</p>
                  <h3>{feature.title}</h3>
                  <ul>
                    {feature.highlights.map((highlight) => (
                      <li key={highlight}>{highlight}</li>
                    ))}
                  </ul>
                  <Disclosure tone="safe">{feature.boundary}</Disclosure>
                  <p>
                    <Link href={feature.href}>
                      Explore the related product story
                      <ArrowRight aria-hidden="true" size={16} />
                    </Link>
                  </p>
                </article>
              ))}
            </div>
          </div>
        </section>

        <section
          aria-labelledby="feature-human-control-title"
          className="marketing-section"
        >
          <div className="marketing-container marketing-content-grid">
            <article className="marketing-content-card">
              <h2 id="feature-human-control-title">
                When StayZa should ask again
              </h2>
              <p>
                Missing dates, unclear guest counts, uncertain names,
                unsupported policy questions, or conflicting details require
                clarification. Guessing is not a valid fallback.
              </p>
            </article>
            <article className="marketing-content-card">
              <h2>When hotel staff should take over</h2>
              <p>
                Safety issues, disputes, unusual negotiation, refunds,
                paid-booking cancellation, cash handling, physical reception, or
                insufficient confidence require a callback, handoff, or manual
                path.
              </p>
            </article>
          </div>
        </section>

        <CtaBand
          description="See how a fictional enquiry moves across communication, deterministic verification, and staff recovery without touching a live hotel system."
          eyebrow="Try the product story"
          primary={{ href: "/demo", label: "Open synthetic demo" }}
          secondary={{ href: "/security", label: "Read the safety model" }}
          title="Follow each feature through a bounded journey"
        />
      </PublicPage>
    </PublicSiteLayout>
  );
}
