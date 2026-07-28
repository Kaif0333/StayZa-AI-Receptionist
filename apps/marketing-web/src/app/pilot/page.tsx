import {
  Check,
  CircleDollarSign,
  Gauge,
  ShieldCheck,
  UsersRound,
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
import { createPublicMetadata } from "../../lib/site-metadata";

export const metadata = createPublicMetadata({
  title: "Supervised Pilot | StayZa",
  description:
    "Understand the configurable StayZa Founding Hotel pilot hypothesis and the gates before live activity.",
  path: "/pilot",
});

export default function PilotPage() {
  return (
    <PublicSiteLayout>
      <PublicPage
        visualVariant="pilot"
        eyebrow="Configurable launch hypothesis"
        title="A small, supervised pilot with a hard stop button."
        description="The intended first live slice is deliberately narrow: one qualified property, a controlled use case, clear human recovery, measured cost, and evidence reviewed before every expansion."
        actions={[
          { href: "/founding-hotels", label: "Review candidate fit" },
          {
            href: "/security",
            label: "Review safety model",
            variant: "secondary",
          },
        ]}
      >
        <section className="marketing-section">
          <div className="marketing-container">
            <SectionHeading
              eyebrow="Pilot shape"
              title="Useful learning without pretending readiness"
            />
            <div className="marketing-content-grid">
              <article className="marketing-pricing-card" data-featured="true">
                <span className="marketing-pill">Non-binding hypothesis</span>
                <h3>{foundingPilotHypothesis.name}</h3>
                <p className="marketing-pricing-card__price">
                  {foundingPilotHypothesis.price}
                  <small> + applicable GST</small>
                </p>
                <ul>
                  <li>
                    <Check aria-hidden="true" size={16} />
                    {foundingPilotHypothesis.durationDays} days
                  </li>
                  <li>
                    <Check aria-hidden="true" size={16} />
                    {foundingPilotHypothesis.propertyLimit} property
                  </li>
                  <li>
                    <Check aria-hidden="true" size={16} />
                    {foundingPilotHypothesis.liveAiMinutes} live AI minutes
                  </li>
                  {foundingPilotHypothesis.includes.map((item) => (
                    <li key={item}>
                      <Check aria-hidden="true" size={16} />
                      {item}
                    </li>
                  ))}
                </ul>
              </article>
              <div className="marketing-content-card">
                <h2>Must be true before a live minute</h2>
                <ul>
                  <li>Discovery evidence supports the candidate workflow.</li>
                  <li>
                    Agreements, eligible funding, and a hard INR spend cap are
                    current.
                  </li>
                  <li>
                    Provider, language, privacy, recording, and
                    telephone-quality gates pass.
                  </li>
                  <li>
                    Inventory authority and a safe staff transfer destination
                    are verified.
                  </li>
                  <li>
                    Rollback, manual operation, support, monitoring, and pause
                    controls are tested.
                  </li>
                  <li>A responsible human explicitly accepts readiness.</li>
                </ul>
              </div>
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
              eyebrow="Operating principles"
              title="Small by design, measurable by evidence"
            />
            <div className="marketing-feature-grid">
              <FeatureCard
                Icon={Gauge}
                title="Hard limits"
                description="Property, usage, concurrency, cost, and availability limits stay explicit."
                note="Expansion requires a new decision."
              />
              <FeatureCard
                Icon={UsersRound}
                title="Supervised operation"
                description="Hotel staff and StayZa owners observe, recover, and pause the route."
                note="The AI is not an exception authority."
              />
              <FeatureCard
                Icon={ShieldCheck}
                title="Fail-closed controls"
                description="Provider, language, property, and global pause paths default to safe states."
                note="Uncertainty does not become a booking."
              />
              <FeatureCard
                Icon={CircleDollarSign}
                title="Measured economics"
                description="Usage and outcome evidence tests whether value and provider cost can support a business."
                note="Revenue claims require real evidence."
              />
            </div>
          </div>
        </section>

        <CtaBand
          title="Start with discovery, not activation"
          description="Review whether the property and operating team fit the candidate wedge before sharing business information."
          primary={{
            href: "/founding-hotels",
            label: "Review founding-hotel fit",
          }}
          secondary={{ href: "/demo", label: "Explore the demo" }}
        />
      </PublicPage>
    </PublicSiteLayout>
  );
}
