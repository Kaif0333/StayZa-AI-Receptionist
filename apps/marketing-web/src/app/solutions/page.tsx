import Link from "next/link";
import { ArrowRight, Building2 } from "lucide-react";

import {
  Disclosure,
  PublicPage,
  SectionHeading,
} from "../../components/public-site/page-shell";
import { PublicSiteLayout } from "../../components/public-site/site-layout";
import { solutions } from "../../content/site-content";
import { createPublicMetadata } from "../../lib/site-metadata";

export const metadata = createPublicMetadata({
  title: "Hotel Solutions | StayZa",
  description:
    "Explore factual StayZa product examples for supported hospitality property types without unsupported per-property features.",
  path: "/solutions",
});

export default function SolutionsPage() {
  return (
    <PublicSiteLayout>
      <PublicPage
        visualVariant="solutions"
        eyebrow="Property-specific examples"
        title="One careful product model, explained in familiar hotel contexts."
        description="The same authority boundaries apply everywhere: AI communicates, deterministic services validate, verified events establish online payment state, and hotel staff control exceptions."
        actions={[
          { href: "/product", label: "Explore the product" },
          {
            href: "/founding-hotels",
            label: "Review candidate fit",
            variant: "secondary",
          },
        ]}
      >
        <section className="marketing-section">
          <div className="marketing-container">
            <SectionHeading
              eyebrow="Supported examples"
              title="Choose a property context"
              description="These pages adapt factual examples only. They do not promise a provider, integration, feature, or pilot fit for a particular property."
            />
            <div className="marketing-content-grid marketing-content-grid--three">
              {solutions.map((solution) => (
                <article className="marketing-content-card" key={solution.slug}>
                  <Building2 aria-hidden="true" size={24} />
                  <p className="marketing-eyebrow">{solution.eyebrow}</p>
                  <h2>{solution.title}</h2>
                  <p>{solution.summary}</p>
                  <Link className="marketing-inline-link" href={solution.href}>
                    Explore this example
                    <ArrowRight aria-hidden="true" size={16} />
                  </Link>
                </article>
              ))}
            </div>
            <Disclosure tone="info">
              Property suitability is established through discovery and current
              technical evidence. A public example is not compatibility or
              acceptance evidence.
            </Disclosure>
          </div>
        </section>
      </PublicPage>
    </PublicSiteLayout>
  );
}
