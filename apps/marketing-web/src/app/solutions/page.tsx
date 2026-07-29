import Link from "next/link";
import {
  ArrowRight,
  BadgeCheck,
  Building2,
  Route,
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
import { solutions } from "../../content/site-content";
import { createPublicMetadata } from "../../lib/site-metadata";

export const metadata = createPublicMetadata({
  title: "Hotel Solutions | StayZa",
  description:
    "Explore illustrative StayZa product examples for candidate hospitality contexts without unsupported per-property promises.",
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
        <EditorialStory
          action={{
            href: "#property-contexts",
            label: "Choose a property context",
            variant: "secondary",
          }}
          caption="Generated campaign artwork showing representative Indian hospitality contexts; not customer properties, integrations, compatibility evidence, or deployed StayZa locations."
          description="The setting can change—from a city hotel to a villa, lodge, hostel, PG, resort, or service apartment—while the responsibility model stays consistent."
          eyebrow="Designed for hospitality context"
          imageAlt="A panoramic sequence of contemporary Indian hotel, villa, lodge, hostel, PG, resort, and service-apartment spaces"
          imageHeight={788}
          imagePosition="center"
          imageSrc="/images/marketing/solutions/india-hospitality-contexts-desktop-v2.png"
          imageWidth={1995}
          layout="wide"
          mobileImageHeight={1086}
          mobileImagePosition="center"
          mobileImageSrc="/images/marketing/solutions/india-hospitality-contexts-mobile-v2.png"
          mobileImageWidth={1448}
          points={[
            "Property facts come from approved sources, not model memory.",
            "Unsupported workflows are identified during discovery, not hidden.",
            "Exceptions and operational judgement remain with the hotel team.",
          ]}
          title="Different properties. One visible authority model."
          tone="safe"
        />

        <section className="marketing-section">
          <div className="marketing-container" id="property-contexts">
            <SectionHeading
              eyebrow="Illustrative property contexts"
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

        <section className="marketing-section marketing-section--soft">
          <div className="marketing-container">
            <SectionHeading
              align="center"
              description="A property page can change the example and vocabulary. It cannot quietly change where truth, permission, or operational responsibility lives."
              eyebrow="Consistent by design"
              title="The same three safeguards travel to every context"
            />
            <div className="marketing-feature-grid">
              <FeatureCard
                description="Rooms, rates, taxes, policies, availability, and approved amenities must come from the property's accepted source of truth."
                Icon={BadgeCheck}
                note="The model does not create property facts."
                title="Approved property truth"
                visualVariant="safe"
              />
              <FeatureCard
                description="The enquiry moves through explicit clarification, validation, recovery, and confirmation steps instead of one unconstrained response."
                Icon={Route}
                note="Unsupported paths stop or hand off."
                title="A bounded workflow"
                visualVariant="workflow"
              />
              <FeatureCard
                description="Named hotel staff retain authority over exceptions, disputes, physical operations, unusual arrangements, and readiness decisions."
                Icon={UsersRound}
                note="Human control remains visible and revocable."
                title="Hotel-owned decisions"
                visualVariant="human-control"
              />
            </div>
          </div>
        </section>

        <CtaBand
          description="Explore the product model first, then review whether a tightly bounded discovery conversation makes sense for your property."
          eyebrow="From context to fit"
          primary={{ href: "/product", label: "Explore the product" }}
          secondary={{
            href: "/founding-hotels",
            label: "Review candidate fit",
          }}
          title="Choose the workflow before choosing the technology"
        />
      </PublicPage>
    </PublicSiteLayout>
  );
}
