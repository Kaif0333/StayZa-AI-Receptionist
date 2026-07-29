import {
  CtaBand,
  PublicPage,
  SectionHeading,
} from "../../components/public-site/page-shell";
import { PublicSiteLayout } from "../../components/public-site/site-layout";
import { frequentlyAskedQuestions } from "../../content/site-content";
import { hasPublicConversationChannel } from "../../features/leads/lead-intake-config";
import { createPublicMetadata } from "../../lib/site-metadata";

export const metadata = createPublicMetadata({
  title: "Frequently Asked Questions | StayZa",
  description:
    "Straight answers about StayZa's product, pilot, pricing, public data boundary, security, and access.",
  path: "/faq",
});

const categories = [
  ...new Set(frequentlyAskedQuestions.map((item) => item.category)),
];

export default function FaqPage() {
  const conversationAvailable = hasPublicConversationChannel();

  return (
    <PublicSiteLayout>
      <PublicPage
        visualVariant="faq"
        eyebrow="Straight answers"
        title="Questions before a hotel conversation."
        description="StayZa is under development. These answers separate the intended product from current public evidence and avoid promises that only a real pilot can prove."
        actions={[
          { href: "/demo", label: "Open synthetic demo" },
          {
            href: "/contact",
            label: conversationAvailable
              ? "Contact the team"
              : "Check contact availability",
            variant: "secondary",
          },
        ]}
      >
        <section className="marketing-section">
          <div className="marketing-container marketing-faq-page">
            {categories.map((category) => (
              <section key={category}>
                <SectionHeading title={category} />
                <div className="marketing-faq-list">
                  {frequentlyAskedQuestions
                    .filter((item) => item.category === category)
                    .map((item) => (
                      <details key={item.id}>
                        <summary>{item.question}</summary>
                        <p>{item.answer}</p>
                      </details>
                    ))}
                </div>
              </section>
            ))}
          </div>
        </section>
        <CtaBand
          title="Still deciding where to start?"
          description="Choose the synthetic demo for product education or review the Founding Hotel criteria before a business discussion."
          primary={{ href: "/demo", label: "Explore the demo" }}
          secondary={{
            href: "/founding-hotels",
            label: "Review candidate fit",
          }}
        />
      </PublicPage>
    </PublicSiteLayout>
  );
}
