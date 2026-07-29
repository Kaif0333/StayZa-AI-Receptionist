import type { Metadata } from "next";
import { Building2, Database, MessageSquareText } from "lucide-react";

import { ContactBoundary } from "../../components/public-site/contact-boundary";
import {
  Disclosure,
  PublicPage,
  SectionHeading,
} from "../../components/public-site/page-shell";
import { PublicSiteLayout } from "../../components/public-site/site-layout";

export const metadata: Metadata = {
  title: "Contact | StayZa",
  description:
    "Contact StayZa about a high-level business or Founding Hotel enquiry without sharing guest or hotel-operational data.",
};

export default function ContactPage() {
  return (
    <PublicSiteLayout>
      <PublicPage
        visualVariant="contact"
        eyebrow="Public business contact"
        title="Start with the property and the operating problem."
        description="Use the verified public contact path for a high-level business enquiry. This public boundary is not a support inbox for guest, booking, payment, or hotel-operational information."
      >
        <section className="marketing-section">
          <div className="marketing-container marketing-narrow-container">
            <ContactBoundary />
          </div>
        </section>
        <section className="marketing-section marketing-section--soft">
          <div className="marketing-container">
            <SectionHeading
              align="center"
              eyebrow="Before contacting"
              title="Keep the first message small and safe"
            />
            <div className="marketing-content-grid marketing-content-grid--three">
              <article className="marketing-content-card">
                <Building2 aria-hidden="true" size={24} />
                <h2>Useful context</h2>
                <p>
                  Property type, city, approximate room band, current enquiry
                  workflow, and a business contact role.
                </p>
              </article>
              <article className="marketing-content-card">
                <MessageSquareText aria-hidden="true" size={24} />
                <h2>Useful question</h2>
                <p>
                  What repeated enquiry or booking-follow-through problem would
                  you like the StayZa team to understand?
                </p>
              </article>
              <article className="marketing-content-card">
                <Database aria-hidden="true" size={24} />
                <h2>Do not send</h2>
                <p>
                  Guest data, inventory, rates, policies, bookings, payment
                  information, documents, credentials, secrets, or production
                  logs.
                </p>
              </article>
            </div>
            <Disclosure tone="safe">
              No contact form on this page retains browser data. If the
              configured public channel is unavailable, submission remains
              disabled instead of silently queueing information.
            </Disclosure>
          </div>
        </section>
      </PublicPage>
    </PublicSiteLayout>
  );
}
