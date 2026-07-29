import type { Metadata } from "next";
import Link from "next/link";
import { notFound } from "next/navigation";
import {
  ArrowRight,
  Building2,
  ClipboardCheck,
  Headphones,
  ShieldCheck,
} from "lucide-react";

import {
  CtaBand,
  Disclosure,
  FeatureCard,
  PublicPage,
  SectionHeading,
} from "../../../components/public-site/page-shell";
import { PublicSiteLayout } from "../../../components/public-site/site-layout";
import { findSolution, solutions } from "../../../content/site-content";
import { hasPublicConversationChannel } from "../../../features/leads/lead-intake-config";
import {
  createPrivateRouteMetadata,
  createPublicMetadata,
} from "../../../lib/site-metadata";

interface SolutionPageProps {
  params: Promise<{ "property-type": string }>;
}

export const dynamicParams = false;

export function generateStaticParams() {
  return solutions.map((solution) => ({ "property-type": solution.slug }));
}

export async function generateMetadata({
  params,
}: SolutionPageProps): Promise<Metadata> {
  const { "property-type": propertyType } = await params;
  const solution = findSolution(propertyType);

  if (!solution) {
    return createPrivateRouteMetadata(
      "Solution not found | StayZa",
      "The requested StayZa property scenario is not available.",
    );
  }

  return createPublicMetadata({
    title: `${solution.title} | StayZa`,
    description: solution.summary,
    path: solution.href,
  });
}

export default async function SolutionPage({ params }: SolutionPageProps) {
  const { "property-type": propertyType } = await params;
  const solution = findSolution(propertyType);

  if (!solution) {
    notFound();
  }

  const conversationAvailable = hasPublicConversationChannel();
  const propertyCallToAction =
    solution.callToAction.href === "/contact" && !conversationAvailable
      ? {
          href: "/founding-hotels",
          label: "Review candidate fit",
        }
      : solution.callToAction;

  return (
    <PublicSiteLayout>
      <PublicPage
        visualVariant="solutions"
        actions={[
          {
            href: propertyCallToAction.href,
            label: propertyCallToAction.label,
          },
          {
            href: "/demo",
            label: "Explore synthetic demo",
            variant: "secondary",
          },
        ]}
        aside={<Disclosure tone="warm">{solution.fitNote}</Disclosure>}
        description={solution.summary}
        eyebrow={solution.eyebrow}
        title={solution.title}
      >
        <section className="marketing-section">
          <div className="marketing-container">
            <SectionHeading
              description="The same safe product architecture applies to every property. A property-specific page changes the operating context, not the underlying capabilities."
              eyebrow="Discovery before activation"
              title="What a workable fit would need"
            />
            <div className="marketing-feature-grid">
              <FeatureCard
                description={solution.needs[0]}
                Icon={Building2}
                title="Reliable property truth"
              />
              <FeatureCard
                description={solution.needs[1]}
                Icon={ClipboardCheck}
                title="Named operational authority"
              />
              <FeatureCard
                description={solution.needs[2]}
                Icon={Headphones}
                title="A practical recovery path"
              />
            </div>
          </div>
        </section>

        <section
          aria-labelledby="solution-response-title"
          className="marketing-section marketing-section--soft"
        >
          <div className="marketing-container marketing-content-grid">
            <article className="marketing-content-card">
              <p className="marketing-eyebrow">Designed response</p>
              <h2 id="solution-response-title">How the product may help</h2>
              <ul>
                {solution.designedResponse.map((item) => (
                  <li key={item}>{item}</li>
                ))}
              </ul>
            </article>
            <article className="marketing-content-card">
              <p className="marketing-eyebrow">Non-negotiable boundary</p>
              <h2>What this scenario does not prove</h2>
              <p>{solution.boundary}</p>
              <Disclosure tone="safe">
                <ShieldCheck aria-hidden="true" size={16} /> Hotel staff retain
                exceptions and deterministic services retain room, price,
                payment, and booking truth.
              </Disclosure>
            </article>
          </div>
        </section>

        <section className="marketing-section">
          <div className="marketing-container">
            <SectionHeading
              description="These pages are discovery scenarios, not customer case studies or compatibility claims."
              eyebrow="Other property contexts"
              title="Explore another candidate scenario"
            />
            <div className="marketing-content-grid">
              {solutions
                .filter((item) => item.slug !== solution.slug)
                .map((item) => (
                  <article className="marketing-content-card" key={item.slug}>
                    <h3>{item.title}</h3>
                    <p>{item.summary}</p>
                    <Link href={item.href}>
                      View this scenario
                      <ArrowRight aria-hidden="true" size={16} />
                    </Link>
                  </article>
                ))}
            </div>
          </div>
        </section>

        <CtaBand
          description="Review the fit criteria before sharing business details. No provider, pilot, or production use is activated from this website."
          eyebrow="Property discovery"
          primary={{
            href: propertyCallToAction.href,
            label: propertyCallToAction.label,
          }}
          secondary={{ href: "/how-it-works", label: "See the safe workflow" }}
          title="Discuss the property, workflow, and recovery path"
        />
      </PublicPage>
    </PublicSiteLayout>
  );
}
