import Link from "next/link";
import {
  BedDouble,
  Bot,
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
  EditorialStory,
  FeatureCard,
  PublicPage,
  SectionHeading,
} from "../../components/public-site/page-shell";
import { PublicSiteLayout } from "../../components/public-site/site-layout";
import { claimSafeCopy, featureGroups } from "../../content/site-content";
import { createPublicMetadata } from "../../lib/site-metadata";

export const metadata = createPublicMetadata({
  title: "Product | StayZa AI Front Desk",
  description:
    "Explore StayZa's intended hotel enquiry, booking-continuation, room-workspace, payment-safety, and human-handoff product experience.",
  path: "/product",
});

const featureIcons = [
  Headphones,
  BedDouble,
  MessageCircleMore,
  ReceiptIndianRupee,
  LayoutDashboard,
  UserRoundCheck,
] as const;

const authorityLayers = [
  {
    Icon: Bot,
    title: "Conversation layer",
    description:
      "The AI asks focused questions, explains validated results, confirms important details, and recognises when a person should take over.",
  },
  {
    Icon: ShieldCheck,
    title: "Deterministic truth layer",
    description:
      "Backend services, approved hotel data, and verified provider events establish availability, quote, hold, payment, and booking state.",
  },
  {
    Icon: UserRoundCheck,
    title: "Hotel control layer",
    description:
      "Authorised staff retain control of exceptions, unusual requests, disputes, refunds, paid-booking cancellation, and physical reception.",
  },
] as const;

export default function ProductPage() {
  return (
    <PublicSiteLayout>
      <PublicPage
        visualVariant="product"
        actions={[
          { href: "/demo", label: "Explore the synthetic demo" },
          {
            href: "/how-it-works",
            label: "See the complete workflow",
            variant: "secondary",
          },
        ]}
        aside={
          <Disclosure tone="safe">
            {claimSafeCopy.productStatusDisclosure} The public preview uses no
            live hotel, guest, provider, inventory, payment, or booking data.
          </Disclosure>
        }
        description="StayZa is building a hospitality-specific front desk that can help with guest communication while verified systems and hotel teams retain authority over every commercial and operational fact."
        eyebrow="Product under development"
        title="One careful path from hotel enquiry to booking follow-through"
      >
        <section className="marketing-section">
          <div className="marketing-container">
            <SectionHeading
              align="center"
              description="A language model is useful for communication. It is not the source of truth for rooms, money, permissions, or booking state."
              eyebrow="Clear responsibility"
              title="Three layers, with a visible authority boundary"
            />
            <div className="marketing-feature-grid">
              {authorityLayers.map(({ Icon, description, title }) => (
                <FeatureCard
                  description={description}
                  Icon={Icon}
                  key={title}
                  title={title}
                />
              ))}
            </div>
          </div>
        </section>

        <EditorialStory
          action={{
            href: "/how-it-works#workflow-recovery-title",
            label: "See the handoff path",
            variant: "secondary",
          }}
          caption="Generated campaign artwork illustrating human ownership; not a StayZa employee, customer property, live handoff, or production result."
          description="A useful front desk does not pretend uncertainty has disappeared. It makes the right facts visible, preserves context, and gives an authorised hotel teammate a calm way to take over."
          eyebrow="Human control is part of the product"
          imageAlt="Indian hotel colleagues reviewing a guest request together at a boutique-hotel front desk"
          imageHeight={1024}
          imagePosition="47% center"
          imageSrc="/images/marketing/human-control/hotel-team-handoff-v1.webp"
          imageWidth={1536}
          mediaSide="start"
          points={[
            "Uncertainty, exceptions, and unusual requests move to a named person.",
            "The handoff carries useful context without inventing a decision.",
            "Hotel staff can pause, correct, or continue the guest journey.",
          ]}
          title="A graceful handoff is a feature, not a failure."
          tone="safe"
        />

        <section className="marketing-section marketing-section--soft">
          <div className="marketing-container">
            <SectionHeading
              description="Each capability is paired with the boundary that keeps a generated response from becoming hotel truth."
              eyebrow="Front Desk product shape"
              title="Connected capabilities, bounded decisions"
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

        <section
          aria-labelledby="product-status-title"
          className="marketing-section"
        >
          <div className="marketing-container marketing-content-grid">
            <article className="marketing-content-card">
              <h2 id="product-status-title">
                What this website can show today
              </h2>
              <ul>
                <li>A deterministic, fictional enquiry-to-booking story</li>
                <li>Theme-aware public product and pricing education</li>
                <li>
                  The intended safeguards, authority boundaries, and recovery
                  paths
                </li>
                <li>A separate route for existing hotels to sign in</li>
              </ul>
              <Link
                className="marketing-button marketing-button--secondary"
                href="/demo"
              >
                Open the synthetic demo
              </Link>
            </article>
            <article className="marketing-content-card">
              <h2>What it does not claim</h2>
              <ul>
                <li>
                  No customer deployment, provider activation, or live hotel
                  connection
                </li>
                <li>
                  No active language-quality, accuracy, uptime, or revenue
                  promise
                </li>
                <li>
                  No checkout, room reservation, payment processing, or booking
                  confirmation
                </li>
                <li>
                  No replacement for hotel staff or responsibility for physical
                  operations
                </li>
              </ul>
              <Link
                className="marketing-button marketing-button--secondary"
                href="/security"
              >
                Review the control model
              </Link>
            </article>
          </div>
        </section>

        <CtaBand
          description="Step through the fictional journey, then use the discovery path to discuss whether the product shape fits your property."
          eyebrow="Product education"
          primary={{ href: "/demo", label: "Explore the demo" }}
          secondary={{
            href: "/founding-hotels",
            label: "Review candidate fit",
          }}
          title="See how the boundaries work together"
        />
      </PublicPage>
    </PublicSiteLayout>
  );
}
