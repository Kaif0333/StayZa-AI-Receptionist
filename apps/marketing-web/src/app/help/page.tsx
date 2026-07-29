import Link from "next/link";
import { ArrowRight, CircleHelp } from "lucide-react";

import {
  PublicPage,
  SectionHeading,
} from "../../components/public-site/page-shell";
import { PublicSiteLayout } from "../../components/public-site/site-layout";
import { helpSummary } from "../../content/site-content";
import { createPublicMetadata } from "../../lib/site-metadata";

export const metadata = createPublicMetadata({
  title: "Help | StayZa",
  description:
    "Choose public product help, Founding Hotel guidance, security information, contact, or existing hotel sign-in.",
  path: "/help",
});

export default function HelpPage() {
  return (
    <PublicSiteLayout>
      <PublicPage
        visualVariant="help"
        eyebrow="Choose the right boundary"
        title="Help without sending sensitive information to the wrong place."
        description="Public product education needs no account. Authorised hotel operations belong behind the separate sign-in boundary."
      >
        <section className="marketing-section">
          <div className="marketing-container">
            <SectionHeading
              eyebrow="How can we help?"
              title="Pick the path that matches your need"
            />
            <div className="marketing-content-grid">
              {Object.entries(helpSummary).map(([key, option]) => (
                <article className="marketing-content-card" key={key}>
                  <CircleHelp aria-hidden="true" size={24} />
                  <h2>{option.title}</h2>
                  <p>{option.summary}</p>
                  <Link
                    className="marketing-inline-link"
                    href={option.action.href}
                  >
                    {option.action.label}
                    <ArrowRight aria-hidden="true" size={16} />
                  </Link>
                </article>
              ))}
            </div>
          </div>
        </section>
      </PublicPage>
    </PublicSiteLayout>
  );
}
