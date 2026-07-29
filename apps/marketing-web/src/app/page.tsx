import Image from "next/image";
import Link from "next/link";
import {
  ArrowRight,
  BedDouble,
  Bot,
  Check,
  ClipboardCheck,
  Handshake,
  Headphones,
  MessageCircleMore,
  ReceiptIndianRupee,
  ShieldCheck,
  Sparkles,
  Languages,
  UserRoundCheck,
} from "lucide-react";

import { HomeHero } from "../components/home/hero";
import { GuestJourneyPreview } from "../components/home/guest-journey-preview";
import { ProductConsolePreview } from "../components/home/product-console-preview";
import {
  CtaBand,
  Disclosure,
  FeatureCard,
  SectionHeading,
} from "../components/public-site/page-shell";
import { PublicSiteLayout } from "../components/public-site/site-layout";
import {
  featureGroups,
  frequentlyAskedQuestions,
  pricingPlans,
  solutions,
  workflowSteps,
} from "../content/site-content";
import { createPublicMetadata } from "../lib/site-metadata";

export const metadata = createPublicMetadata({
  title: "StayZa | A careful AI front desk for Indian hotels",
  description:
    "Explore StayZa's hospitality-specific AI front-desk vision, truthful synthetic demo, launch hypotheses, and Founding Hotel discovery path.",
  path: "/",
});

const featureIcons = [
  Headphones,
  BedDouble,
  MessageCircleMore,
  ReceiptIndianRupee,
  ClipboardCheck,
  UserRoundCheck,
] as const;

function getSolutionLinkLabel(title: string) {
  const label = title.replace(/^A |^Clear |^Grounded |^Policy-aware /, "");

  return `${label.charAt(0).toUpperCase()}${label.slice(1)}`;
}

export default function HomePage() {
  return (
    <PublicSiteLayout>
      <HomeHero />

      <section
        className="marketing-section marketing-home-capabilities"
        aria-labelledby="capabilities-title"
        data-visual="capability-signals"
      >
        <div className="marketing-container">
          <SectionHeading
            id="capabilities-title"
            align="center"
            eyebrow="A complete front-desk flow"
            title="Everything your hotel team needs to respond with confidence"
            description="One hospitality-focused experience for conversations, verified room facts, guest continuation, staff visibility, and safe recovery."
          />
          <div className="marketing-feature-grid">
            {featureGroups.map((feature, index) => (
              <FeatureCard
                description={feature.summary}
                Icon={featureIcons[index] ?? Sparkles}
                key={feature.id}
                title={feature.title}
                visualVariant={feature.id}
              />
            ))}
          </div>
          <Disclosure>
            These cards describe intended product behavior. Availability, rates,
            policies, payments, bookings, and staff permissions remain
            controlled by verified deterministic systems and responsible people.
          </Disclosure>
          <div className="marketing-section__action">
            <Link
              className="marketing-inline-link"
              href="/features"
              prefetch={false}
            >
              Explore every capability and safety boundary
              <ArrowRight aria-hidden="true" size={17} />
            </Link>
          </div>
        </div>
      </section>

      <section
        className="marketing-section marketing-section--soft marketing-home-workspace"
        aria-labelledby="workspace-title"
        data-visual="verified-workspace"
      >
        <div className="marketing-container">
          <SectionHeading
            id="workspace-title"
            eyebrow="One clear operating picture"
            title="A calm workspace built around verified hotel truth"
            description="Rooms, enquiries, handoffs, and next steps come together in one simple surface for authorised hotel teams. Every item in this preview is synthetic."
          />
          <ProductConsolePreview />
          <Disclosure tone="safe">
            Every room, guest label, enquiry, and status shown above is
            fictional. The preview reads no hotel system and changes no booking
            or payment state.
          </Disclosure>
        </div>
      </section>

      <section
        className="marketing-section marketing-home-journey"
        aria-labelledby="guest-journey-title"
        data-visual="conversation-journey"
      >
        <div className="marketing-container">
          <SectionHeading
            id="guest-journey-title"
            eyebrow="From a short call to a reviewable next step"
            title="Make the journey visible before asking a guest to continue"
            description="The intended experience keeps the spoken conversation concise, then presents critical details in a reviewable messaging card—with explicit consent and a staff-assisted alternative."
          />
          <GuestJourneyPreview />
          <div className="marketing-section__action">
            <Link
              className="marketing-inline-link"
              href="/demo"
              prefetch={false}
            >
              Step through the deterministic scenario
              <ArrowRight aria-hidden="true" size={17} />
            </Link>
          </div>
        </div>
      </section>

      <section
        className="marketing-section marketing-section--soft marketing-home-solutions"
        aria-labelledby="solutions-title"
        data-visual="property-keyrack"
      >
        <div className="marketing-container">
          <SectionHeading
            id="solutions-title"
            eyebrow="One product model, familiar property contexts"
            title="See how the same careful boundaries apply across hospitality"
            description="Property pages use factual examples only. They do not invent a specialised module, integration, provider, or automatic pilot fit."
          />
          <figure
            className="marketing-property-rail"
            data-motion="media"
            data-motion-loop
          >
            <Image
              alt=""
              fill
              sizes="(max-width: 768px) 100vw, 1280px"
              src="/images/marketing/property-contexts/india-hospitality-property-rail-v1.webp"
            />
            <figcaption>
              <strong>Illustrative Indian hospitality contexts</strong>
              <span>
                Generated campaign artwork · no customer property or deployment
              </span>
            </figcaption>
          </figure>
          <div className="marketing-solution-links">
            {solutions.map((solution) => (
              <Link
                data-motion="surface"
                data-visual={solution.slug}
                href={solution.href}
                key={solution.slug}
                prefetch={false}
              >
                <span>{getSolutionLinkLabel(solution.title)}</span>
                <ArrowRight aria-hidden="true" size={16} />
              </Link>
            ))}
          </div>
          <Disclosure>
            Discovery must confirm the property&apos;s workflow, inventory
            authority, integrations, language needs, and responsible operator
            before any pilot discussion advances.
          </Disclosure>
        </div>
      </section>

      <section
        className="marketing-section marketing-home-language"
        aria-labelledby="language-title"
        data-visual="voice-benchmark"
      >
        <div className="marketing-container">
          <div className="marketing-language-stage" data-motion="media">
            <Image
              alt=""
              fill
              sizes="(max-width: 768px) 100vw, 1280px"
              src="/images/marketing/voice/india-first-front-desk-listening-v1.webp"
            />
            <div
              className="marketing-language-stage__copy"
              data-motion="slide-inline"
            >
              <p className="marketing-eyebrow">India-first voice quality</p>
              <h2 id="language-title">
                Language quality before language quantity
              </h2>
              <p>
                StayZa&apos;s voice goal is clear, natural Indian hospitality
                speech. Each language and accent profile must pass separate
                recognition, pronunciation, critical-field, interruption,
                latency, and telephone-audio benchmarks before it can be enabled
                for a live property.
              </p>
              <Link
                className="marketing-inline-link"
                href="/faq"
                prefetch={false}
              >
                Read the current language answer
                <ArrowRight aria-hidden="true" size={16} />
              </Link>
            </div>
          </div>
          <div className="marketing-language-benchmarks" data-motion="surface">
            <div
              aria-hidden="true"
              className="marketing-language-signal"
              data-motion-loop
            >
              <span className="marketing-language-signal__orbit" />
              <span className="marketing-language-signal__core">
                {Array.from({ length: 11 }, (_, index) => (
                  <i key={index} />
                ))}
              </span>
            </div>
            <div className="marketing-language-benchmarks__intro">
              <span>
                <Languages aria-hidden="true" size={23} />
              </span>
              <div>
                <h3>No language badge before evidence</h3>
                <small>
                  No production language or voice provider is claimed by this
                  public preview.
                </small>
              </div>
            </div>
            <ul>
              <li>Indian names, cities, dates, room types, and amounts</li>
              <li>Clean and 8 kHz telephone audio</li>
              <li>Natural turn-taking, interruption, and recovery</li>
              <li>
                Clarification or human handoff when confidence is insufficient
              </li>
            </ul>
          </div>
        </div>
      </section>

      <section
        className="marketing-section marketing-home-workflow"
        aria-labelledby="workflow-title"
        data-visual="authority-rail"
      >
        <div className="marketing-container marketing-split-heading">
          <SectionHeading
            id="workflow-title"
            eyebrow="How StayZa is intended to work"
            title="A visible authority boundary at every step"
            description="The generated conversation never becomes the source of truth for inventory, price, payment, or booking state."
          />
          <Disclosure>
            This is a product workflow, not a live provider claim. Every public
            interaction remains synthetic until the relevant technical, safety,
            commercial, and responsible-human gates pass.
          </Disclosure>
        </div>
        <div className="marketing-container">
          <ol className="marketing-workflow" data-motion="rail">
            {workflowSteps.slice(0, 5).map((step) => (
              <li data-motion="slide-inline" key={step.id}>
                <span className="marketing-workflow__number">{step.step}</span>
                <div>
                  <span className="marketing-pill">{step.authority}</span>
                  <h3>{step.title}</h3>
                  <p>{step.description}</p>
                </div>
              </li>
            ))}
          </ol>
          <div className="marketing-section__action">
            <Link
              className="marketing-button marketing-button--secondary"
              href="/how-it-works"
              prefetch={false}
            >
              Follow the complete journey
              <ArrowRight aria-hidden="true" size={17} />
            </Link>
          </div>
        </div>
      </section>

      <section
        className="marketing-section marketing-section--soft marketing-home-safety"
        aria-labelledby="control-title"
        data-visual="human-control"
      >
        <div className="marketing-container">
          <div className="marketing-safety-story" data-motion="media">
            <Image
              alt=""
              fill
              sizes="(max-width: 768px) 100vw, 1280px"
              src="/images/marketing/human-control/hotel-team-handoff-v1.webp"
            />
            <div className="marketing-safety-story__content">
              <SectionHeading
                id="control-title"
                eyebrow="Human control is a feature"
                title="Helpful automation without handing judgement to a model"
                description="StayZa is being designed around explicit facts, permissions, provider verification, audit, and recoverable human paths."
              />
              <Link
                className="marketing-inline-link"
                href="/security"
                prefetch={false}
              >
                Read the required control model
                <ArrowRight aria-hidden="true" size={17} />
              </Link>
              <div className="marketing-safety-stack">
                <article
                  className="marketing-safety-card"
                  data-motion="surface"
                >
                  <span>
                    <Bot aria-hidden="true" size={22} />
                  </span>
                  <div>
                    <h3>AI communicates</h3>
                    <p>
                      It asks, explains, clarifies, and hands off. It does not
                      create hotel truth.
                    </p>
                  </div>
                </article>
                <article
                  className="marketing-safety-card"
                  data-motion="surface"
                >
                  <span>
                    <ShieldCheck aria-hidden="true" size={22} />
                  </span>
                  <div>
                    <h3>Verified systems decide</h3>
                    <p>
                      Backend services validate room, rate, tax, policy,
                      payment, and booking state.
                    </p>
                  </div>
                </article>
                <article
                  className="marketing-safety-card"
                  data-motion="surface"
                >
                  <span>
                    <Handshake aria-hidden="true" size={22} />
                  </span>
                  <div>
                    <h3>People own exceptions</h3>
                    <p>
                      Uncertainty leads to clarification, callback, messaging
                      continuation, or hotel staff.
                    </p>
                  </div>
                </article>
              </div>
            </div>
          </div>
        </div>
      </section>

      <section
        className="marketing-section marketing-home-pricing"
        aria-labelledby="pricing-title"
        data-visual="plan-horizon"
      >
        <div className="marketing-container">
          <SectionHeading
            id="pricing-title"
            align="center"
            eyebrow="Transparent launch hypotheses"
            title="Simple plans to test with founding hotels"
            description="These values support discovery and unit-economics work. They are not final public offers or self-service activation."
          />
          <div className="marketing-pricing-grid">
            {pricingPlans.slice(0, 3).map((plan, index) => (
              <article
                className="marketing-pricing-card"
                data-featured={index === 1}
                data-motion="surface"
                key={plan.id}
              >
                {index === 1 ? (
                  <span className="marketing-pill">Discovery focus</span>
                ) : null}
                <h3>{plan.name}</h3>
                <p className="marketing-pricing-card__price">
                  {plan.monthlyPrice}
                  <small>/month + applicable GST</small>
                </p>
                <p>{plan.summary}</p>
                <ul>
                  <li>
                    <Check aria-hidden="true" size={16} />
                    Up to {plan.aiMinutes} AI minutes
                  </li>
                  <li>
                    <Check aria-hidden="true" size={16} />
                    Up to {plan.roomLimit} rooms
                  </li>
                  <li>
                    <Check aria-hidden="true" size={16} />
                    {plan.staffUserLimit} staff users
                  </li>
                </ul>
                <Link
                  className="marketing-button marketing-button--secondary"
                  href="/pricing"
                  prefetch={false}
                >
                  Review hypothesis
                </Link>
              </article>
            ))}
          </div>
          <Disclosure tone="warm">
            Prices, limits, overage, eligibility, and availability require an
            active versioned sales offer. No checkout or production activation
            occurs on this website.
          </Disclosure>
        </div>
      </section>

      <section
        className="marketing-section marketing-section--soft marketing-home-faq"
        aria-labelledby="faq-title"
        data-visual="question-field"
      >
        <div className="marketing-container marketing-faq-layout">
          <SectionHeading
            id="faq-title"
            eyebrow="Straight answers"
            title="Questions hotel teams ask first"
            description="We would rather state a limitation clearly than turn a roadmap item into a marketing claim."
          />
          <div className="marketing-faq-list">
            {frequentlyAskedQuestions.slice(0, 5).map((item) => (
              <details data-motion="note" key={item.id}>
                <summary>{item.question}</summary>
                <p>{item.answer}</p>
              </details>
            ))}
            <Link
              className="marketing-inline-link"
              href="/faq"
              prefetch={false}
            >
              Read all frequently asked questions
              <ArrowRight aria-hidden="true" size={17} />
            </Link>
          </div>
        </div>
      </section>

      <CtaBand
        eyebrow="See the intended experience"
        title="Explore a careful hotel enquiry journey"
        description="Use the deterministic synthetic demo, then review whether your property could fit a supervised Founding Hotel discovery path."
        primary={{ href: "/demo", label: "Open synthetic demo" }}
        secondary={{
          href: "/founding-hotels",
          label: "Review founding-hotel fit",
        }}
      />
    </PublicSiteLayout>
  );
}
