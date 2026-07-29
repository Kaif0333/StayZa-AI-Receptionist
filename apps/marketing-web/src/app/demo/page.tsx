import { Eye, LockKeyhole, ShieldCheck } from "lucide-react";

import {
  CtaBand,
  Disclosure,
  FeatureCard,
  PublicPage,
  SectionHeading,
} from "../../components/public-site/page-shell";
import { PublicSiteLayout } from "../../components/public-site/site-layout";
import { claimSafeCopy } from "../../content/site-content";
import { SyntheticCallDemo } from "../../features/demo/synthetic-call-demo";
import { getPublicLeadIntakeConfig } from "../../features/leads/lead-intake-config";
import { LeadIntakeSurface } from "../../features/leads/lead-intake-surface";
import { createPublicMetadata } from "../../lib/site-metadata";

export const metadata = createPublicMetadata({
  title: "Synthetic product demo | StayZa",
  description:
    "Step through a deterministic, fictional StayZa hotel enquiry journey with no live call, provider, payment, room, guest, or booking.",
  path: "/demo",
});

export default function DemoPage() {
  const leadConfig = getPublicLeadIntakeConfig();
  const conversationAvailable =
    leadConfig.enabled || leadConfig.contactEmail !== null;

  return (
    <PublicSiteLayout>
      <PublicPage
        visualVariant="demo"
        actions={[
          { href: "#interactive-demo", label: "Start the synthetic journey" },
          {
            href: "#guided-demo-request",
            label: conversationAvailable
              ? "Request a guided demo"
              : "Check guided-demo availability",
            variant: "secondary",
          },
        ]}
        aside={
          <Disclosure tone="warm">
            {claimSafeCopy.syntheticDemoLabel} It cannot reserve a room, send a
            message, take payment, or confirm a booking.
          </Disclosure>
        }
        description="Inspect a fictional hotel enquiry one step at a time. The transcript shows how conversational help, deterministic checks, verified events, and human recovery are intended to remain separate."
        eyebrow="Interactive synthetic experience"
        title="See the product story without touching a live hotel"
      >
        <section className="marketing-section marketing-section--compact">
          <div className="marketing-container">
            <SectionHeading
              align="center"
              description="Every name, room, message, state, and event is fictional and stays inside this browser demonstration."
              eyebrow="Know what you are viewing"
              title="A product explanation, not a live service"
            />
            <div className="marketing-feature-grid">
              <FeatureCard
                description="No microphone, phone line, recording, telephony, speech, language-model, messaging, or payment provider is connected."
                Icon={LockKeyhole}
                title="No live provider"
              />
              <FeatureCard
                description="The scenario uses a fixed sequence so you can inspect every authority boundary without an unpredictable generated result."
                Icon={Eye}
                title="Deterministic and reviewable"
              />
              <FeatureCard
                description="Nothing on this page changes inventory, quote, hold, payment, reservation, room, or hotel-workspace state."
                Icon={ShieldCheck}
                title="No operational effect"
              />
            </div>
          </div>
        </section>

        <section
          aria-label="Interactive synthetic demonstration"
          className="marketing-section marketing-section--soft"
          id="interactive-demo"
        >
          <div className="marketing-container">
            <SyntheticCallDemo />
          </div>
        </section>

        <section
          aria-labelledby="demo-interpretation-title"
          className="marketing-section"
        >
          <div className="marketing-container marketing-content-grid">
            <article className="marketing-content-card">
              <h2 id="demo-interpretation-title">
                What the transcript demonstrates
              </h2>
              <ul>
                <li>Clarification before a room check</li>
                <li>Deterministic authority for availability and quote</li>
                <li>Explicit review of critical booking details</li>
                <li>Verified-event authority for online payment state</li>
                <li>A staff recovery path when automation should stop</li>
              </ul>
            </article>
            <article className="marketing-content-card">
              <h2>What it cannot establish</h2>
              <ul>
                <li>
                  Voice quality, latency, language quality, or recognition
                  accuracy
                </li>
                <li>Compatibility with a hotel system or external provider</li>
                <li>
                  Production readiness, customer deployment, or pilot acceptance
                </li>
                <li>
                  A real room, price, payment, booking, guest, or hotel result
                </li>
              </ul>
            </article>
          </div>
        </section>

        <section
          aria-label="Request a guided StayZa demo"
          className="marketing-section marketing-section--soft"
          id="guided-demo-request"
        >
          <div className="marketing-container marketing-narrow-container">
            <LeadIntakeSurface leadType="demo" />
          </div>
        </section>

        <CtaBand
          description="Review the candidate criteria, inventory-authority expectations, recovery path, and release gates before starting a business-fit conversation."
          eyebrow="After the demo"
          primary={{
            href: "/founding-hotels",
            label: "Review founding-hotel fit",
          }}
          secondary={{
            href: "/contact",
            label: conversationAvailable
              ? "Ask a product question"
              : "View contact availability",
          }}
          title="Move from product education to careful discovery"
        />
      </PublicPage>
    </PublicSiteLayout>
  );
}
