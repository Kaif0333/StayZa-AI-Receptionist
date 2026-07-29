import Link from "next/link";
import {
  Check,
  FileCheck2,
  IndianRupee,
  Landmark,
  MessageSquareText,
  ShieldCheck,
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
import {
  claimSafeCopy,
  foundingPilotHypothesis,
  frequentlyAskedQuestions,
  pricingPlans,
} from "../../content/site-content";
import { getPublicLeadIntakeConfig } from "../../features/leads/lead-intake-config";
import { createPublicMetadata } from "../../lib/site-metadata";

export const metadata = createPublicMetadata({
  title: "Pricing hypotheses | StayZa",
  description:
    "Review StayZa's current configurable, non-binding launch and Founding Hotel pricing hypotheses.",
  path: "/pricing",
});

function formatLimit(value: number | null, unit: string) {
  return value === null
    ? `Custom ${unit}`
    : `${value.toLocaleString("en-IN")} ${unit}`;
}

export default function PricingPage() {
  const leadConfig = getPublicLeadIntakeConfig();
  const conversationAvailable =
    leadConfig.enabled || leadConfig.contactEmail !== null;
  const pricingQuestions = frequentlyAskedQuestions.filter(
    (item) => item.category === "Pricing" || item.category === "Pilot",
  );

  return (
    <PublicSiteLayout>
      <PublicPage
        visualVariant="pricing"
        actions={[
          {
            href: "/contact",
            label: conversationAvailable
              ? "Request a plan discussion"
              : "Check discussion availability",
          },
          {
            href: "/founding-hotels",
            label: "Review pilot fit",
            variant: "secondary",
          },
        ]}
        aside={
          <Disclosure tone="warm">
            {claimSafeCopy.pricingDisclosure} No checkout, subscription,
            provider activation, or production access occurs on this page.
          </Disclosure>
        }
        description="These unchanged values are published for transparent commercial discovery and unit-economics testing. They are not final offers and do not provide self-service activation."
        eyebrow="Configurable launch hypotheses"
        title="Clear numbers, clearly labelled as hypotheses"
      >
        <section className="marketing-section">
          <div className="marketing-container">
            <SectionHeading
              align="center"
              description="All plans are hypotheses, exclude applicable GST, and require a current versioned sales offer."
              eyebrow="Monthly plan baseline"
              title="Compare the current launch assumptions"
            />
            <div className="marketing-pricing-grid">
              {pricingPlans.map((plan) => (
                <article className="marketing-pricing-card" key={plan.id}>
                  <span className="marketing-pill">Launch hypothesis</span>
                  <h3>{plan.name}</h3>
                  <p className="marketing-pricing-card__price">
                    {plan.monthlyPrice}
                    <small>
                      {plan.monthlyPriceInr === null
                        ? " — discussion led"
                        : "/month + applicable GST"}
                    </small>
                  </p>
                  <p>{plan.summary}</p>
                  <ul>
                    <li>
                      <Check aria-hidden="true" size={16} />
                      {formatLimit(plan.aiMinutes, "AI minutes")}
                    </li>
                    <li>
                      <Check aria-hidden="true" size={16} />
                      {formatLimit(plan.roomLimit, "rooms")}
                    </li>
                    <li>
                      <Check aria-hidden="true" size={16} />
                      {formatLimit(plan.staffUserLimit, "staff users")}
                    </li>
                    <li>
                      <Check aria-hidden="true" size={16} />
                      {formatLimit(
                        plan.concurrentAiCalls,
                        "concurrent AI calls",
                      )}
                    </li>
                    <li>
                      <Check aria-hidden="true" size={16} />
                      {plan.analyticsHistory} analytics history
                    </li>
                    <li>
                      <Check aria-hidden="true" size={16} />
                      {plan.overagePerMinuteInr === null
                        ? "Custom overage discussion"
                        : `₹${plan.overagePerMinuteInr}/minute overage hypothesis`}
                    </li>
                    <li>
                      <Check aria-hidden="true" size={16} />
                      Complete core Front Desk feature set
                    </li>
                  </ul>
                  <Link
                    className="marketing-button marketing-button--secondary"
                    href={
                      conversationAvailable
                        ? plan.callToAction.href
                        : "/founding-hotels"
                    }
                  >
                    {conversationAvailable
                      ? plan.callToAction.label
                      : "Review launch fit"}
                  </Link>
                </article>
              ))}
            </div>
            <Disclosure tone="warm">
              Prices, included usage, overage, retention, availability, and
              eligibility remain configurable and subject to measured provider
              costs, signed terms, funding, technical readiness, and responsible
              approval.
            </Disclosure>
          </div>
        </section>

        <section
          aria-labelledby="commercial-path-title"
          className="marketing-section marketing-section--soft"
        >
          <div className="marketing-container">
            <SectionHeading
              align="center"
              description="There is no public checkout. Any later fee follows a human-reviewed, traceable path with a clear scope and verified destination."
              eyebrow="What happens next"
              id="commercial-path-title"
              title="A simple commercial path without payment surprises"
            />
            <div className="marketing-feature-grid marketing-feature-grid--four">
              <FeatureCard
                Icon={MessageSquareText}
                description="Discuss property fit, intended scope, operating constraints, and the evidence still required."
                note="Share business context only—never guest or operational data."
                title="1. Review fit"
                visualVariant="conversation"
              />
              <FeatureCard
                Icon={FileCheck2}
                description="Receive a current written offer that identifies plan assumptions, applicable GST, invoice terms, scope, and expiry."
                note="Published hypotheses are not an invoice or final offer."
                title="2. Receive a versioned offer"
                visualVariant="document"
              />
              <FeatureCard
                Icon={Landmark}
                description="If every gate is approved, use only a verified StayZa-owned bank-transfer, UPI, invoice, or payment-link channel."
                note="Confirm the beneficiary and written reference before paying."
                title="3. Use a verified channel"
                visualVariant="verified-payment"
              />
              <FeatureCard
                Icon={ShieldCheck}
                description="A named StayZa owner verifies funds and readiness before any account, provider, or pilot activation."
                note="A screenshot or message alone never confirms payment."
                title="4. Activate only after verification"
                visualVariant="safe"
              />
            </div>
            <Disclosure tone="safe">
              This path is for a future StayZa platform or pilot fee. Guest room
              payments remain separate and must use the hotel&apos;s own
              merchant account and approved payment process.
            </Disclosure>
          </div>
        </section>

        <EditorialStory
          action={{
            href: "/security",
            label: "Review the control model",
            variant: "secondary",
          }}
          caption="Generated campaign artwork illustrating commercial review; not a StayZa customer, employee, signed offer, payment receipt, or activation evidence."
          description="A price card is useful for planning. It is not enough to authorise money or activate a hotel. The payable scope must remain written, current, traceable, and tied to a verified StayZa-owned destination."
          eyebrow="Clarity before payment"
          imageAlt="An Indian hotel owner and advisor carefully reviewing a written commercial proposal and tablet together"
          imageHeight={992}
          imagePosition="50% center"
          imageSrc="/images/marketing/pricing/verified-commercial-review-v2.png"
          imageWidth={1586}
          mediaSide="start"
          points={[
            "Confirm the exact scope, taxes, limits, support, expiry, and cancellation terms.",
            "Verify the beneficiary and payment reference through an approved channel.",
            "Treat screenshots and messages as evidence to review—not proof of activation.",
          ]}
          title="Review the written offer before money moves."
          tone="warm"
        />

        <section
          aria-labelledby="pilot-pricing-title"
          className="marketing-section"
        >
          <div className="marketing-container marketing-safety-grid">
            <div>
              <SectionHeading
                description="A supervised first-property path with explicit gates, a hard scope, and no free production traffic."
                eyebrow="Founding Hotel hypothesis"
                title={`${foundingPilotHypothesis.price} for ${foundingPilotHypothesis.durationDays} supervised days`}
              />
              <Disclosure tone="warm">
                {foundingPilotHypothesis.disclosure}
              </Disclosure>
            </div>
            <article className="marketing-content-card">
              <IndianRupee aria-hidden="true" size={26} />
              <h2 id="pilot-pricing-title">Current pilot baseline</h2>
              <ul>
                <li>{foundingPilotHypothesis.propertyLimit} property</li>
                <li>{foundingPilotHypothesis.liveAiMinutes} live AI minutes</li>
                <li>
                  {foundingPilotHypothesis.durationDays}-day supervised pilot
                </li>
                {foundingPilotHypothesis.includes.map((item) => (
                  <li key={item}>{item}</li>
                ))}
              </ul>
              <Link
                className="marketing-button marketing-button--secondary"
                href={foundingPilotHypothesis.callToAction.href}
              >
                {foundingPilotHypothesis.callToAction.label}
              </Link>
            </article>
          </div>
        </section>

        <section className="marketing-section">
          <div className="marketing-container">
            <SectionHeading
              align="center"
              description="The commercial path starts with fit, evidence, and a discussion—not a checkout button."
              eyebrow="Pricing questions"
              title="What these values do and do not mean"
            />
            <div className="marketing-faq-list">
              {pricingQuestions.map((item) => (
                <details key={item.id}>
                  <summary>{item.question}</summary>
                  <p>{item.answer}</p>
                </details>
              ))}
            </div>
            <Disclosure tone="safe">
              <ShieldCheck aria-hidden="true" size={16} /> Any later paid
              activation requires a named owner, INR cap, expiry, monitoring,
              quota alerts, and a shutoff or manual-fallback rule.
            </Disclosure>
          </div>
        </section>

        <CtaBand
          description="Share only business-fit questions. Do not send guest details, booking data, rates, policies, payment information, identity documents, credentials, or secrets."
          eyebrow="Commercial discovery"
          primary={{
            href: "/contact",
            label: conversationAvailable
              ? "Request a plan discussion"
              : "Check discussion availability",
          }}
          secondary={{ href: "/faq", label: "Read all questions" }}
          title="Discuss fit before any commercial commitment"
        />
      </PublicPage>
    </PublicSiteLayout>
  );
}
