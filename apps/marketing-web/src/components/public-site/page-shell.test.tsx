import { render, screen } from "@testing-library/react";
import { Building2 } from "lucide-react";
import { describe, expect, it, vi } from "vitest";

import { EditorialStory, FeatureCard } from "./page-shell";

vi.mock("next/image", () => ({
  default: ({
    alt,
    height,
    width,
  }: {
    alt: string;
    height: number;
    width: number;
  }) => (
    <span aria-label={alt} data-height={height} data-width={width} role="img" />
  ),
}));

describe("public page-shell storytelling", () => {
  it("renders an editorial story with truthful media semantics and a working action", () => {
    render(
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
