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
import { AuthorityNarrative } from "../../components/public-site/authority-narrative";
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
    id: "conversation",
    step: 1,
    Icon: Bot,
    title: "Conversation layer",
    description:
      "The AI asks focused questions, explains validated results, confirms important details, and recognises when a person should take over.",
  },
  {
    id: "deterministic-truth",
    step: 2,
    Icon: ShieldCheck,
    title: "Deterministic truth layer",
    description:
      "Backend services, approved hotel data, and verified provider events establish availability, quote, hold, payment, and booking state.",
  },
  {
    id: "hotel-control",
    step: 3,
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
        <section
          aria-labelledby="product-authority-title"
          className="marketing-section"
        >
          <div className="marketing-container">
            <SectionHeading
              align="center"
              description="A language model is useful for communication. It is not the source of truth for rooms, money, permissions, or booking state."
              eyebrow="Clear responsibility"
              id="product-authority-title"
              title="Three layers, with a visible authority boundary"
            />
            <AuthorityNarrative
              id="product-authority"
              items={authorityLayers}
            />
          </div>
        </section>

        <EditorialStory
          action={{
            href: "/demo",
            label: "Explore the product demo",
            variant: "secondary",
          }}
          caption="Actual code-rendered StayZa synthetic workspace using fictional sample data; no live hotel, guest, call, payment, inventory, or provider connection."
          description="The workspace brings room context, enquiry follow-through, simulated call outcomes, and staff review into one calm view while every authoritative decision remains with verified systems and authorised hotel teammates."
          eyebrow="The product, not a stock metaphor"
          imageAlt="StayZa synthetic hotel operations workspace showing room status, simulated voice-call outcomes, and human-handoff controls"
          imageHeight={1846}
          imageKind="product"
          imagePosition="44% center"
          imageSrc="/images/marketing/product/stayza-synthetic-operations-workspace-v2.png"
          imageWidth={2560}
          mediaSide="start"
          points={[
            "Synthetic room and enquiry context stays visibly separate from live hotel truth.",
            "Call outcomes remain drafts until the deterministic workflow validates them.",
            "Staff can review, correct, pause, or hand off every sensitive path.",
          ]}
          title="See the workspace hotel teams would actually use."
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
