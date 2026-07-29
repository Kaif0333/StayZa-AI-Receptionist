import { Disclosure, PublicPage } from "../components/public-site/page-shell";
import { PublicSiteLayout } from "../components/public-site/site-layout";
import { createPrivateRouteMetadata } from "../lib/site-metadata";

export const metadata = createPrivateRouteMetadata(
  "Page not found | StayZa",
  "The requested StayZa public page could not be found.",
);

export default function NotFound() {
  return (
    <PublicSiteLayout>
      <PublicPage
        visualVariant="help"
        eyebrow="404 — page not found"
        title="That page is not part of the public StayZa experience."
        description="The address may have changed, or the page may no longer be available. You can return to the public product story or explore how StayZa is being designed."
        actions={[
          { href: "/", label: "Return home" },
          {
            href: "/product",
            label: "Explore the product",
            variant: "secondary",
          },
        ]}
      >
        <section className="marketing-section marketing-section--compact">
          <div className="marketing-container">
            <Disclosure tone="info">
              Public product, pricing, demonstration, help, and legal pages do
              not require sign-in. Existing hotel users can use the separate
              hotel sign-in path.
            </Disclosure>
          </div>
        </section>
      </PublicPage>
    </PublicSiteLayout>
  );
}
