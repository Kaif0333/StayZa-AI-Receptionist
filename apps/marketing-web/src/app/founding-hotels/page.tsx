import type { Metadata } from "next";
import {
  BadgeCheck,
  Building2,
  ClipboardList,
  ShieldCheck,
  UserRoundCheck,
  XCircle,
} from "lucide-react";

import {
  CtaBand,
  Disclosure,
  FeatureCard,
  PublicPage,
  SectionHeading,
} from "../../components/public-site/page-shell";
import { PublicSiteLayout } from "../../components/public-site/site-layout";
import { foundingPilotHypothesis } from "../../content/site-content";
import { getPublicLeadIntakeConfig } from "../../features/leads/lead-intake-config";
import { LeadIntakeSurface } from "../../features/leads/lead-intake-surface";

export const metadata: Metadata = {
  title: "Founding Hotels | StayZa",
  description:
    "Review StayZa's evidence-led Founding Hotel discovery criteria and supervised pilot gates.",
};

const fitSignals = [
  "An owner-led, single-property Indian hotel or lodge",
  "Approximately 15–50 rooms with conventional inventory",
  "Meaningful phone and WhatsApp enquiry volume",
  "A named owner or manager who can champion the work",
  "A reliable source for rooms, rates, taxes, and policies",
  "A staff callback and manual-operation path",
];

const earlyDisqualifiers = [
  "No accountable person for daily decisions and escalation",
  "Conflicting or uncontrolled room inventory across channels",
  "A required PMS, OTA, or package workflow outside the approved slice",
  "Expectation of unsupervised launch or autonomous exceptions",
  "No safe staff handoff, callback, or service-recovery path",
  "Inability to complete agreements, privacy, funding, or safety gates",
];

export default function FoundingHotelsPage() {
  const leadConfig = getPublicLeadIntakeConfig();
  const conversationAvailable =
    leadConfig.enabled || leadConfig.contactEmail !== null;

  return (
    <PublicSiteLayout>
      <PublicPage
        visualVariant="founding-hotels"
        eyebrow="Evidence before expansion"
        title="Help shape a careful AI front desk for Indian hotels."
        description="The Founding Hotel path begins with discovery—not a sales checkout. Together we test the real workflow, current alternatives, operational authority, and whether a tightly supervised pilot is responsible and commercially useful."
        actions={[
          { href: "#fit", label: "Review candidate fit" },
          {
            href: "#founding-hotel-enquiry",
            label: conversationAvailable
              ? "Request a discovery conversation"
              : "Check discovery availability",
            variant: "secondary",
          },
        ]}
        aside={
          <div className="marketing-content-card">
            <span className="marketing-pill">Configurable hypothesis</span>
            <h2>{foundingPilotHypothesis.name} pilot</h2>
            <p className="marketing-pricing-card__price">
              {foundingPilotHypothesis.price}
              <small> + applicable GST</small>
            </p>
            <ul className="marketing-check-list">
              <li>
                {foundingPilotHypothesis.durationDays}-day supervised pilot
              </li>
              <li>
                {foundingPilotHypothesis.propertyLimit} candidate property
              </li>
              <li>
                {foundingPilotHypothesis.liveAiMinutes} live AI minutes only
                after every gate
              </li>
            </ul>
          </div>
        }
      >
        <section className="marketing-section" id="fit">
          <div className="marketing-container">
            <SectionHeading
              eyebrow="Candidate launch wedge"
              title="What may make a property worth discovering"
              description="These are research hypotheses, not claims about every hotel and not automatic eligibility."
            />
            <div className="marketing-content-grid">
              <article className="marketing-content-card">
                <BadgeCheck aria-hidden="true" size={24} />
                <h2>Useful fit signals</h2>
                <ul>
                  {fitSignals.map((item) => (
                    <li key={item}>{item}</li>
                  ))}
                </ul>
              </article>
              <article className="marketing-content-card">
                <XCircle aria-hidden="true" size={24} />
                <h2>Pause or disqualify early</h2>
                <ul>
                  {earlyDisqualifiers.map((item) => (
                    <li key={item}>{item}</li>
                  ))}
                </ul>
              </article>
            </div>
            <Disclosure tone="warm">
              {foundingPilotHypothesis.disclosure}
            </Disclosure>
          </div>
        </section>

        <section className="marketing-section marketing-section--soft">
          <div className="marketing-container">
            <SectionHeading
              align="center"
              eyebrow="A gated path"
              title="Discovery does not equal deployment"
              description="Each decision is separate, documented, and reversible."
            />
            <div className="marketing-feature-grid">
              <FeatureCard
                Icon={ClipboardList}
                title="1. Discovery"
                description="Understand call patterns, staff workflow, current alternatives, inventory authority, language needs, and success criteria."
                note="No live provider or hotel connection."
              />
              <FeatureCard
                Icon={Building2}
                title="2. Technical fit"
                description="Confirm property data, operating boundaries, fallback, integration constraints, and a feasible simulator-first slice."
                note="Complex requirements can stop the path."
              />
              <FeatureCard
                Icon={ShieldCheck}
                title="3. Safety and agreements"
                description="Complete privacy, recording, commercial, support, cost-cap, provider, and rollback decisions."
                note="Missing evidence means no live activity."
              />
              <FeatureCard
                Icon={UserRoundCheck}
                title="4. Responsible approval"
                description="A named human accepts readiness before any funded, supervised live route can begin."
                note="Approval stays revocable."
              />
            </div>
          </div>
        </section>

        <section
          aria-label="Founding Hotel business enquiry"
          className="marketing-section"
          id="founding-hotel-enquiry"
        >
          <div className="marketing-container marketing-narrow-container">
            <LeadIntakeSurface leadType="founding_hotel" />
          </div>
        </section>

        <CtaBand
          title="Prefer to understand the product first?"
          description="The public simulator shows the intended conversation and authority boundaries without contacting a provider or hotel system."
          primary={{ href: "/demo", label: "Open synthetic demo" }}
          secondary={{ href: "/pilot", label: "Review pilot gates" }}
        />
      </PublicPage>
    </PublicSiteLayout>
  );
}
