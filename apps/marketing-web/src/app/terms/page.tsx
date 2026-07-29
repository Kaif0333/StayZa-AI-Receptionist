import {
  CircleDollarSign,
  FileCheck2,
  FlaskConical,
  Scale,
} from "lucide-react";

import {
  CtaBand,
  Disclosure,
  FeatureCard,
  PublicPage,
  SectionHeading,
} from "../../components/public-site/page-shell";
import { PublicSiteLayout } from "../../components/public-site/site-layout";
import { legalSummaries } from "../../content/site-content";
import { hasPublicConversationChannel } from "../../features/leads/lead-intake-config";
import { createPublicMetadata } from "../../lib/site-metadata";

export const metadata = createPublicMetadata({
  title: "Website Terms Summary | StayZa",
  description:
    "Read the StayZa public website, synthetic demonstration, pricing-hypothesis, and pilot-boundary terms summary.",
  path: "/terms",
});

export default function TermsPage() {
  const terms = legalSummaries.terms;
  const conversationAvailable = hasPublicConversationChannel();
  const termsContactLabel = conversationAvailable
    ? "Ask a terms question"
    : "Check contact availability";

  return (
    <PublicSiteLayout>
      <PublicPage
        visualVariant="terms"
        eyebrow="Public website terms summary"
        title={terms.title}
        description={terms.summary}
        actions={[
          { href: "/demo", label: "Explore the demo" },
          {
            href: "/contact",
            label: termsContactLabel,
            variant: "secondary",
          },
        ]}
      >
        <section className="marketing-section">
          <div className="marketing-container">
            <Disclosure tone="warm">
              This is a concise pre-revenue website summary. Reviewed entity
              details, governing law, notices, liability, acceptable-use terms,
              and production service terms must be approved before commercial
              launch.
            </Disclosure>
            <SectionHeading
              eyebrow="What using this site means"
              title="Education is not activation"
            />
            <div className="marketing-feature-grid">
              <FeatureCard
                Icon={FlaskConical}
                title="Synthetic means fictional"
                description="Demonstrated guests, hotels, rooms, calls, messages, events, payments, metrics, and bookings are not real."
                note="No provider or hotel system is contacted."
              />
              <FeatureCard
                Icon={CircleDollarSign}
                title="Prices are hypotheses"
                description="Visible values preserve the approved commercial assumptions for discovery and cost validation."
                note="They are not checkout offers and exclude applicable GST."
              />
              <FeatureCard
                Icon={FileCheck2}
                title="Pilot requires agreements"
                description="Discovery, a page visit, a message, or a demo does not accept a property or authorise live activity."
                note="Every applicable gate and responsible approval must pass."
              />
              <FeatureCard
                Icon={Scale}
                title="Hotel authority remains"
                description="Hotel staff retain responsibility for physical service, cash, safety, disputes, exceptions, refunds, and paid-booking cancellation."
                note="StayZa does not override property policy."
              />
            </div>
            <article className="marketing-content-card marketing-content-card--spaced">
              <h2>Key summary points</h2>
              <ul>
                {terms.points.map((point) => (
                  <li key={point}>{point}</li>
                ))}
              </ul>
            </article>
          </div>
        </section>
        <CtaBand
          title="Need clarity before a business discussion?"
          description="Read the FAQ or use the verified public contact channel without including sensitive or operational information."
          primary={{ href: "/faq", label: "Read the FAQ" }}
          secondary={{ href: terms.action.href, label: termsContactLabel }}
        />
      </PublicPage>
    </PublicSiteLayout>
  );
}
