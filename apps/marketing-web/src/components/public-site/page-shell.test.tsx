import { render, screen } from "@testing-library/react";
import { Building2 } from "lucide-react";
import type { CSSProperties } from "react";
import { describe, expect, it, vi } from "vitest";

import { EditorialStory, FeatureCard, PublicPage } from "./page-shell";

vi.mock("./route-hero-visual", () => ({
  RouteHeroVisual: () => <div data-testid="route-hero-visual" />,
}));

vi.mock("next/image", () => ({
  getImageProps: ({
    alt,
    className,
    height,
    sizes,
    src,
    style,
    width,
  }: {
    alt: string;
    className: string;
    height: number;
    sizes: string;
    src: string;
    style?: CSSProperties;
    width: number;
  }) => ({
    props: {
      alt,
      className,
      "data-height": height,
      "data-width": width,
      height,
      sizes,
      src,
      srcSet: `${src} 1x`,
      style,
      width,
    },
  }),
}));

describe("public page-shell storytelling", () => {
  it("keeps route-hero copy and actions flat while marking only its visual plane for depth", () => {
    const { container } = render(
      <PublicPage
        actions={[{ href: "/demo", label: "Explore demo" }]}
        description="A truthful route introduction."
        eyebrow="Product"
        title="A careful product story"
        visualVariant="product"
      >
        <section>Complete route content</section>
      </PublicPage>,
    );

    expect(
      screen.getByRole("heading", { name: "A careful product story" }),
    ).toBeVisible();
    expect(screen.getByRole("link", { name: /Explore demo/i })).toHaveAttribute(
      "href",
      "/demo",
    );
    expect(screen.getByText("Complete route content")).toBeVisible();
    expect(
      container.querySelector(".marketing-page-hero__grid"),
    ).toHaveAttribute("data-spatial-stage", "route-hero");
    expect(
      container.querySelector(".marketing-page-hero__media"),
    ).toHaveAttribute("data-spatial-scroll", "route-hero");
    expect(
      container.querySelector(".marketing-page-hero__grid > div:first-child"),
    ).not.toHaveAttribute("data-spatial-scroll");
  });

  it("renders an editorial story with truthful media semantics and a working action", () => {
    const { container } = render(
      <EditorialStory
        action={{
          href: "/founding-hotels",
          label: "Review candidate fit",
          variant: "secondary",
        }}
        caption="Illustrative scene; not a customer or deployed property."
        description="A factual explanation of the intended workflow."
        eyebrow="Illustrative context"
        imageAlt="Indian hotel team reviewing a workflow"
        imageHeight={821}
        imageSrc="/images/example.webp"
        imageWidth={1915}
        mobileImageHeight={1200}
        mobileImageSrc="/images/example-mobile.webp"
        mobileImageWidth={1600}
        points={[
          "Approved property truth remains authoritative.",
          "Hotel staff retain control.",
        ]}
        title="A bounded story"
      />,
    );

    expect(
      screen.getByRole("heading", { name: "A bounded story" }),
    ).toBeVisible();
    expect(screen.getAllByRole("listitem")).toHaveLength(2);
    expect(
      screen.getByRole("link", { name: /Review candidate fit/i }),
    ).toHaveAttribute("href", "/founding-hotels");
    expect(
      screen.getByRole("img", {
        name: "Indian hotel team reviewing a workflow",
      }),
    ).toHaveAttribute("data-width", "1915");
    expect(
      screen.getByText(/not a customer or deployed property/i),
    ).toBeVisible();
    expect(container.querySelector("figure")).toBeInTheDocument();
    expect(container.querySelector("figure")).toHaveAttribute(
      "data-motion",
      "slide-inline",
    );
    expect(container.querySelector("figure")).toHaveAttribute(
      "data-spatial-scroll",
      "editorial-media",
    );
    expect(container.querySelector("figure")).not.toHaveAttribute(
      "data-motion-loop",
    );
    expect(
      container.querySelector(".marketing-editorial-story__panel"),
    ).toHaveAttribute("data-pointer-field");
    expect(container.querySelector("figcaption")).toHaveTextContent(
      /not a customer or deployed property/i,
    );
    expect(container.querySelector("source")).toHaveAttribute(
      "srcset",
      "/images/example-mobile.webp 1x",
    );
  });

  it("turns a feature card into a semantic link only when a destination exists", () => {
    const { rerender } = render(
      <FeatureCard
        description="Read the product model."
        href="/product"
        Icon={Building2}
        title="Evaluate the product"
      />,
    );

    expect(
      screen.getByRole("link", { name: /Evaluate the product/i }),
    ).toHaveAttribute("href", "/product");
    expect(
      screen.getByRole("link", { name: /Evaluate the product/i }),
    ).toHaveAttribute("data-pointer-field");

    rerender(
      <FeatureCard
        description="A non-interactive product principle."
        Icon={Building2}
        title="Human control"
      />,
    );
    expect(
      screen.queryByRole("link", { name: /Human control/i }),
    ).not.toBeInTheDocument();
  });
});
