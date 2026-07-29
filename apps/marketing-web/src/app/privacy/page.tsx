import {
  Database,
  Eraser,
  EyeOff,
  LockKeyhole,
  ShieldAlert,
} from "lucide-react";

import {
  CtaBand,
  Disclosure,
  FeatureCard,
  PublicPage,
  SectionHeading,
} from "../../components/public-site/page-shell";
import { PublicSiteLayout } from "../../components/public-site/site-layout";
import { legalSummaries } from "../../content/site-content";
import { hasPublicConversationChannel } from "../../features/leads/lead-intake-config";
import { createPublicMetadata } from "../../lib/site-metadata";

export const metadata = createPublicMetadata({
  title: "Privacy Summary | StayZa",
  description:
    "Read StayZa's pre-revenue public website and business-contact data boundary.",
  path: "/privacy",
});

export default function PrivacyPage() {
  const privacy = legalSummaries.privacy;
  const conversationAvailable = hasPublicConversationChannel();
  const privacyContactLabel = conversationAvailable
    ? "Ask a privacy question"
    : "Check contact availability";

  return (
    <PublicSiteLayout>
      <PublicPage
        visualVariant="privacy"
        eyebrow="Public website privacy summary"
        title={privacy.title}
        description={privacy.summary}
        actions={[
          { href: "/contact", label: privacyContactLabel },
          {
            href: "/security",
            label: "Review the control model",
            variant: "secondary",
          },
        ]}
      >
        <section className="marketing-section">
          <div className="marketing-container">
            <Disclosure tone="warm">
              This is a concise pre-revenue product summary, not a substitute
              for a reviewed production privacy notice. The production notice,
              controller details, processors, lawful bases, rights channel, and
              jurisdiction-specific terms must be approved before durable public
              intake or pilot activation.
            </Disclosure>
            <SectionHeading
              eyebrow="Current public boundary"
              title="Minimise first, then protect"
            />
            <div className="marketing-feature-grid">
              <FeatureCard
                Icon={Database}
                title="Business-contact data only"
                description="When enabled, public intake may accept only the minimum consented fields needed to discuss a hotel business enquiry."
                note="No guest or hotel-operational data."
              />
              <FeatureCard
                Icon={LockKeyhole}
                title="Controls before storage"
                description="Encryption, least privilege, abuse protection, monitoring, backup, export, cost caps, and recovery must operate before durable intake."
                note="Unavailable controls disable submission."
              />
              <FeatureCard
                Icon={Eraser}
                title="Retention and deletion"
                description="Purpose, owner, retention, deletion, access, and evidence must be defined and tested for every retained lead record."
                note="Do not retain browser drafts silently."
              />
              <FeatureCard
                Icon={EyeOff}
                title="Analytics only after a clear choice"
                description="When the optional first-party analytics boundary is enabled, it records only coarse daily page and conversion counts after opt-in."
                note="No visitor ID, fingerprint, referrer, query, or form content."
              />
            </div>
            <article className="marketing-content-card marketing-content-card--spaced">
              <ShieldAlert aria-hidden="true" size={26} />
              <h2>Never submit through the public marketing site</h2>
              <ul>
                {privacy.points.map((point) => (
                  <li key={point}>{point}</li>
                ))}
              </ul>
              <p>
                Also do not send guest names or numbers, bookings, room
                inventory, rates, policies, identity documents, payment data,
                provider credentials, API keys, recordings, transcripts,
                production logs, or secrets.
              </p>
              <p>
                The analytics choice is stored in a first-party preference
                cookie for up to 180 days. Declining does not change access.
                Aggregate counters have a configured retention limit and are
                deleted automatically; analytics failures never block the
                website or lead form.
              </p>
            </article>
          </div>
        </section>
        <CtaBand
          title="Have a business privacy question?"
          description="Use only the verified public contact channel and keep the message free of guest, hotel-operation, payment, identity, credential, and secret data."
          primary={{ href: privacy.action.href, label: privacyContactLabel }}
          secondary={{ href: "/terms", label: "Read website terms" }}
        />
      </PublicPage>
    </PublicSiteLayout>
  );
}
