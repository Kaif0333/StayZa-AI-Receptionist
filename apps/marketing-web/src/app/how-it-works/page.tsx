import Link from "next/link";
import {
  ArrowRight,
  BadgeCheck,
  Bot,
  DatabaseZap,
  Handshake,
  LayoutDashboard,
  ListChecks,
  MessageCircleMore,
  PhoneIncoming,
  ShieldCheck,
} from "lucide-react";

import { AuthorityNarrative } from "../../components/public-site/authority-narrative";
import {
  CtaBand,
  Disclosure,
  FeatureCard,
  PublicPage,
  SectionHeading,
} from "../../components/public-site/page-shell";
import { PublicSiteLayout } from "../../components/public-site/site-layout";
import { claimSafeCopy, workflowSteps } from "../../content/site-content";
import { createPublicMetadata } from "../../lib/site-metadata";

export const metadata = createPublicMetadata({
  title: "How it works | StayZa",
  description:
    "Follow StayZa's intended hotel enquiry-to-booking workflow and see which system or person holds authority at every step.",
  path: "/how-it-works",
});

const workflowIcons = [
  PhoneIncoming,
  ListChecks,
  DatabaseZap,
  Bot,
  MessageCircleMore,
  BadgeCheck,
  LayoutDashboard,
] as const;

const workflowNarrativeSteps = workflowSteps.map((step, index) => ({
  ...step,
  Icon: workflowIcons[index] ?? ShieldCheck,
  boundary: step.safetyNote,
}));

export default function HowItWorksPage() {
  return (
    <PublicSiteLayout>
      <PublicPage
        visualVariant="workflow"
        actions={[
          { href: "/demo", label: "Step through the demo" },
          {
            href: "/security",
            label: "Review safety controls",
            variant: "secondary",
          },
        ]}
        aside={<Disclosure>{claimSafeCopy.syntheticDemoLabel}</Disclosure>}
        description="The intended journey is a chain of explicit responsibilities: the guest provides details, AI communicates, deterministic services validate facts, verified events establish payment state, and hotel staff handle exceptions."
        eyebrow="Enquiry to safe follow-through"
        title="A visible authority boundary at every step"
      >
        <section
          aria-labelledby="workflow-story-title"
          className="marketing-section"
        >
          <div className="marketing-container">
            <SectionHeading
              description="Each step below names both the active authority and the safety condition that must remain true."
              eyebrow="Seven-step product story"
              id="workflow-story-title"
              title="From first question to hotel workspace"
            />
            <AuthorityNarrative
              id="workflow-authority"
              items={workflowNarrativeSteps}
            />
          </div>
        </section>

        <section className="marketing-section marketing-section--soft">
          <div className="marketing-container">
            <SectionHeading
              align="center"
              description="The product is designed so that a fluent answer cannot bypass inventory, payment, permission, or booking controls."
              eyebrow="Separation of responsibility"
              title="Conversation is not transaction authority"
            />
            <div className="marketing-feature-grid">
              <FeatureCard
                description="The AI asks, clarifies, explains, repeats critical fields, and offers a safe next step."
                Icon={Bot}
                note="It cannot create availability, price, policy, payment, or booking state."
                title="AI communicates"
              />
              <FeatureCard
                description="Approved property data and deterministic services validate room, rate, tax, policy, hold, and booking rules."
                Icon={DatabaseZap}
                note="Generated text never replaces backend validation."
                title="Backend services validate"
              />
              <FeatureCard
                description="Online payment state depends on a validated provider event or reconciliation with reference, amount, and currency checks."
                Icon={ShieldCheck}
                note="A screenshot, transcript, or message is not payment proof."
                title="Verified events establish payment"
              />
            </div>
          </div>
        </section>

        <section
          aria-labelledby="workflow-recovery-title"
          className="marketing-section"
        >
          <div className="marketing-container marketing-content-grid">
            <article className="marketing-content-card">
              <Handshake aria-hidden="true" size={26} />
              <h2 id="workflow-recovery-title">
                Recovery is part of the main path
              </h2>
              <p>
                When information is missing, confidence is insufficient, a
                provider is unavailable, or an approval belongs to hotel staff,
                the expected outcome is clarification, messaging continuation,
                callback, or handoff.
              </p>
            </article>
            <article className="marketing-content-card">
              <h2>Every critical detail is confirmed</h2>
              <p>
                Dates, guest count, selected room, final price, important
                policy, and primary guest name must be shown or repeated clearly
                before a payment step. No synthetic step on this website creates
                a real hold or reservation.
              </p>
              <Link href="/demo">
                Explore the fictional journey
                <ArrowRight aria-hidden="true" size={16} />
              </Link>
            </article>
          </div>
        </section>

        <CtaBand
          description="Use step controls to inspect the fictional transcript and see which layer is responsible for each state transition."
          eyebrow="Interactive explanation"
          primary={{ href: "/demo", label: "Open synthetic demo" }}
          secondary={{ href: "/product", label: "Explore the product" }}
          title="See the workflow without touching live hotel data"
        />
      </PublicPage>
    </PublicSiteLayout>
  );
}
