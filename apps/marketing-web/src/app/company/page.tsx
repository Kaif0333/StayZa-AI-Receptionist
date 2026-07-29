import Link from "next/link";
import {
  BadgeCheck,
  Building2,
  Compass,
  FlaskConical,
  Route,
  ShieldCheck,
  UserRoundCheck,
  UsersRound,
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
import { createPublicMetadata } from "../../lib/site-metadata";

export const metadata = createPublicMetadata({
  title: "Company | StayZa",
  description:
    "Learn how StayZa intends to build a careful AI front desk through hotel-operator discovery, deterministic truth, human control, and evidence before scale.",
  path: "/company",
});

const principles = [
  {
    Icon: BadgeCheck,
    title: "Truth before fluency",
    description:
      "A polished response is useful only when room, rate, tax, policy, payment, and booking facts come from an approved deterministic source.",
    note: "The language model communicates; it does not become hotel truth.",
  },
  {
    Icon: UserRoundCheck,
    title: "Human control by design",
    description:
      "Hotel teams retain authority over exceptions, unusual requests, disputes, physical operations, commercial commitments, and go-live decisions.",
    note: "Control must stay visible, practical, and revocable.",
  },
  {
    Icon: FlaskConical,
    title: "Evidence before scale",
    description:
      "StayZa progresses from discovery to synthetic rehearsal, measured evaluation, responsible approval, and only then a tightly scoped live route.",
    note: "A convincing preview is not production evidence.",
  },
] as const;

export default function CompanyPage() {
  return (
    <PublicSiteLayout>
      <PublicPage
        actions={[
          {
            href: "/founding-hotels",
            label: "Explore the Founding Hotel path",
          },
          {
            href: "/product",
            label: "See the product model",
            variant: "secondary",
          },
        ]}
        aside={
          <Disclosure tone="safe">
            StayZa is in active product development. This website explains the
            intended product, control model, and discovery path; it is not
            customer-deployment or provider-activation evidence.
          </Disclosure>
        }
        description="StayZa exists to help modern Indian hotel teams answer more enquiries without giving an AI permission to invent facts, make unsafe decisions, or quietly replace human responsibility."
        eyebrow="Built around hotel reality"
        title="A careful AI front desk, designed to begin with how hotels really work."
        visualVariant="company"
      >
        <EditorialStory
          action={{
            href: "/founding-hotels",
            label: "Help shape the product",
            variant: "secondary",
          }}
          caption="Generated campaign artwork illustrating collaborative product discovery; the people shown are not StayZa employees, customers, or a deployed-hotel team."
          description="The intended discovery path begins by understanding the actual desk: repeat questions, changing inventory, unclear policies, busy handoffs, language needs, payment uncertainty, and the moments where judgement matters."
          eyebrow="Listen before automating"
          imageAlt="A hotel owner and front-desk operator mapping an enquiry and handoff workflow while a product researcher observes"
          imageHeight={1001}
          imagePosition="58% center"
          imageSrc="/images/marketing/company/india-hotel-field-discovery-v2.png"
          imageWidth={1572}
          mediaSide="start"
          points={[
            "Map the current hotel workflow and its real source of truth.",
            "Separate repeatable communication from human judgement.",
            "Define fallback, ownership, cost, and stop conditions before launch.",
          ]}
          title="Build from the front desk outward."
          tone="primary"
        />

        <section className="marketing-section marketing-section--soft">
          <div className="marketing-container">
            <SectionHeading
              align="center"
              description="These principles are product constraints, not decorative values. They shape the architecture, roadmap, pilot gates, and public claims."
              eyebrow="The StayZa standard"
              title="Three principles that should remain true as the company grows"
            />
            <div className="marketing-feature-grid">
              {principles.map(({ Icon, description, note, title }) => (
                <FeatureCard
                  description={description}
                  Icon={Icon}
                  key={title}
                  note={note}
                  title={title}
                  visualVariant="safe"
                />
              ))}
            </div>
          </div>
        </section>

        <section className="marketing-section">
          <div className="marketing-container">
            <SectionHeading
              description="Progress is earned in small, reversible steps. Each stage must produce enough evidence for the next decision."
              eyebrow="How we intend to build"
              title="From hotel discovery to a responsible live route"
            />
            <div className="marketing-feature-grid marketing-feature-grid--four">
              <FeatureCard
                description="Learn the enquiry patterns, staff workflow, approved data, language context, costs, and failure points."
                Icon={Building2}
                note="Start with the real operation."
                title="1. Discover"
                visualVariant="property"
              />
              <FeatureCard
                description="Represent the bounded flow with fictional data before a provider, hotel system, or guest is involved."
                Icon={Route}
                note="Make the authority path visible."
                title="2. Simulate"
                visualVariant="workflow"
              />
              <FeatureCard
                description="Measure critical-field accuracy, latency, handoff, security, privacy, cost, and recovery against explicit gates."
                Icon={ShieldCheck}
                note="Record failures as evidence."
                title="3. Validate"
                visualVariant="safe"
              />
              <FeatureCard
                description="Advance only with a named owner, written scope, funded cap, trained staff, monitoring, fallback, and rollback."
                Icon={UsersRound}
                note="Approval stays revocable."
                title="4. Earn deployment"
                visualVariant="human-control"
              />
            </div>
          </div>
        </section>

        <section
          aria-labelledby="company-current-position-title"
          className="marketing-section marketing-section--soft"
        >
          <div className="marketing-container marketing-content-grid">
            <article className="marketing-content-card">
              <Compass aria-hidden="true" size={26} />
              <h2 id="company-current-position-title">Where StayZa is today</h2>
              <ul>
                <li>A product and evidence system in active development</li>
                <li>A public synthetic experience for product education</li>
                <li>
                  A discovery-led path for a carefully scoped founding hotel
                </li>
                <li>
                  A milestone roadmap that keeps real providers and live traffic
                  gated
                </li>
              </ul>
              <Link
                className="marketing-button marketing-button--secondary"
                href="/founding-hotels"
              >
                Review candidate fit
              </Link>
            </article>
            <article className="marketing-content-card">
              <ShieldCheck aria-hidden="true" size={26} />
              <h2>What this page does not claim</h2>
              <ul>
                <li>No customer, deployment, revenue, or performance claim</li>
                <li>
                  No production voice, telephony, payment, or booking route
                </li>
                <li>No promise that every property or workflow will fit</li>
                <li>
                  No suggestion that generated campaign artwork depicts a real
                  StayZa team or hotel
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
          description="If you operate an Indian hotel and the careful, evidence-led approach matches how you want to work, review the discovery criteria before sharing business context."
          eyebrow="Build with hotel reality"
          primary={{
            href: "/founding-hotels",
            label: "Explore the Founding Hotel path",
          }}
          secondary={{ href: "/resources", label: "Read the public resources" }}
          title="Help shape a front desk that earns trust"
        />
      </PublicPage>
    </PublicSiteLayout>
  );
}
