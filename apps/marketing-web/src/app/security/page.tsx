import {
  Blocks,
  DatabaseZap,
  FileClock,
  KeyRound,
  LockKeyhole,
  RotateCcw,
  ShieldCheck,
  UserRoundCheck,
} from "lucide-react";

import {
  CtaBand,
  Disclosure,
  FeatureCard,
  PublicPage,
  SectionHeading,
} from "../../components/public-site/page-shell";
import { PublicSiteLayout } from "../../components/public-site/site-layout";
import { claimSafeCopy } from "../../content/site-content";
import { hasPublicConversationChannel } from "../../features/leads/lead-intake-config";
import { createPublicMetadata } from "../../lib/site-metadata";

export const metadata = createPublicMetadata({
  title: "Security and Control Model | StayZa",
  description:
    "Review StayZa's required tenant, payment, access, audit, provider, recovery, and data-minimisation control model without unsupported certification claims.",
  path: "/security",
});

export default function SecurityPage() {
  const conversationAvailable = hasPublicConversationChannel();

  return (
    <PublicSiteLayout>
      <PublicPage
        visualVariant="security"
        eyebrow="Trust is an engineering boundary"
        title="Hotel truth stays with verified systems and responsible people."
        description="StayZa's requirements make the generated conversation the communication layer—not the authority for inventory, price, payment, booking, permissions, or exceptions."
        actions={[
          { href: "/how-it-works", label: "Follow the authority flow" },
          {
            href: "/privacy",
            label: "Read the privacy summary",
            variant: "secondary",
          },
        ]}
        aside={
          <Disclosure tone="safe">
            {claimSafeCopy.securityDisclosure}
          </Disclosure>
        }
      >
        <section className="marketing-section">
          <div className="marketing-container">
            <SectionHeading
              align="center"
              eyebrow="Required controls"
              title="Security designed into each product boundary"
              description="These are implementation requirements. A control is not claimed as verified until its milestone evidence is accepted and current."
            />
            <div className="marketing-feature-grid">
              <FeatureCard
                Icon={Blocks}
                title="Tenant isolation"
                description="Organisation and property context must bind every resource, permission, query, object, job, event, and cache key."
                note="Cross-property access must fail closed."
              />
              <FeatureCard
                Icon={KeyRound}
                title="Least privilege"
                description="Role and resource permissions remain backend-enforced, with stronger reauthentication for sensitive actions."
                note="The interface never substitutes for authorisation."
              />
              <FeatureCard
                Icon={DatabaseZap}
                title="Payment verification"
                description="Only validated provider events or reconciliation may establish an online payment result."
                note="Screenshots and model statements are not payment proof."
              />
              <FeatureCard
                Icon={FileClock}
                title="Audit and idempotency"
                description="Critical state changes require traceable actors, inputs, outcomes, deduplication, and recoverable processing."
                note="Retries must not duplicate commercial effects."
              />
              <FeatureCard
                Icon={LockKeyhole}
                title="Data minimisation"
                description="Sensitive data must be limited, encrypted, redacted, retained only as governed, and excluded from broad telemetry."
                note="Public lead intake is a separate narrow boundary."
              />
              <FeatureCard
                Icon={RotateCcw}
                title="Recovery and rollback"
                description="Provider timeouts, uncertainty, and control failures route to clarification, pause, callback, messaging, or staff."
                note="Every real-provider slice needs an independently tested shutoff."
              />
            </div>
          </div>
        </section>

        <section className="marketing-section marketing-section--soft">
          <div className="marketing-container marketing-content-grid">
            <article className="marketing-content-card">
              <ShieldCheck aria-hidden="true" size={26} />
              <h2>What the public site does not claim</h2>
              <ul>
                <li>No external security or compliance certification.</li>
                <li>No completed production-readiness review.</li>
                <li>
                  No guaranteed uptime, accuracy, safety, revenue, or booking
                  result.
                </li>
                <li>
                  No active hotel, guest, provider, payment, or inventory
                  connection.
                </li>
              </ul>
            </article>
            <article className="marketing-content-card">
              <UserRoundCheck aria-hidden="true" size={26} />
              <h2>What responsible operation requires</h2>
              <ul>
                <li>
                  Current evidence, ownership, monitoring, alerts, and incident
                  response.
                </li>
                <li>
                  Provider eligibility, privacy, legal, cost-cap, and
                  data-region decisions.
                </li>
                <li>
                  Tested manual operation, staff transfer, pause, rollback,
                  restore, and support.
                </li>
                <li>
                  Explicit human acceptance before pilot activation or
                  expansion.
                </li>
              </ul>
            </article>
          </div>
        </section>

        <CtaBand
          title="See the boundaries in motion"
          description="The deterministic synthetic demo explains what the AI may communicate, what the backend must validate, and where hotel staff take control."
          primary={{ href: "/demo", label: "Open synthetic demo" }}
          secondary={{
            href: "/contact",
            label: conversationAvailable
              ? "Ask a business security question"
              : "Check contact availability",
          }}
        />
      </PublicPage>
    </PublicSiteLayout>
  );
}
