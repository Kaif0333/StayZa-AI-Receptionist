import { describe, expect, it } from "vitest";

import {
  claimSafeCopy,
  featureGroups,
  footerNavigation,
  forbiddenPublicClaims,
  foundingPilotHypothesis,
  frequentlyAskedQuestions,
  helpSummary,
  legalSummaries,
  pricingPlans,
  primaryNavigation,
  solutions,
  workflowSteps,
} from "./site-content";

function stringsIn(value: unknown): string[] {
  if (typeof value === "string") return [value];
  if (Array.isArray(value)) return value.flatMap(stringsIn);
  if (value && typeof value === "object") {
    return Object.values(value as Record<string, unknown>).flatMap(stringsIn);
  }
  return [];
}

describe("public site content contract", () => {
  it("publishes the planned navigation without an authenticated content gate", () => {
    expect(
      primaryNavigation.map(({ label, href }) => ({ label, href })),
    ).toEqual([
      { label: "Product", href: "/product" },
      { label: "Solutions", href: "/solutions" },
      { label: "Pricing", href: "/pricing" },
      { label: "Resources", href: "/resources" },
      { label: "Company", href: "/company" },
    ]);

    const footerRoutes = footerNavigation.flatMap(({ items }) =>
      items.map(({ href }) => href),
    );
    expect(footerRoutes).toEqual(
      expect.arrayContaining([
        "/product",
        "/features",
        "/how-it-works",
        "/solutions",
        "/solutions/hotels",
        "/solutions/villas",
        "/solutions/lodges",
        "/solutions/hostels",
        "/solutions/pgs",
        "/solutions/resorts",
        "/solutions/service-apartments",
        "/pricing",
        "/demo",
        "/company",
        "/founding-hotels",
        "/pilot",
        "/security",
        "/resources",
        "/faq",
        "/contact",
        "/help",
        "/privacy",
        "/terms",
        "/get-started",
        "/login",
      ]),
    );
    expect(new Set(footerRoutes).size).toBe(footerRoutes.length);
  });

  it("allowlists only the seven Appendix F solution slugs", () => {
    expect(solutions.map(({ slug }) => slug)).toEqual([
      "hotels",
      "villas",
      "lodges",
      "hostels",
      "pgs",
      "resorts",
      "service-apartments",
    ]);
    expect(new Set(solutions.map(({ slug }) => slug)).size).toBe(
      solutions.length,
    );

    for (const solution of solutions) {
      expect(solution.href).toBe(`/solutions/${solution.slug}`);
      expect(solution.example.length).toBeGreaterThan(40);
      expect(solution.fitNote.length).toBeGreaterThan(20);
      expect(solution.boundary.length).toBeGreaterThan(20);
      expect(solution.designedResponse).toEqual(solutions[0].designedResponse);
    }
  });

  it("preserves the unchanged plan and overage hypotheses", () => {
    expect(
      pricingPlans.map(
        ({
          name,
          monthlyPrice,
          monthlyPriceInr,
          aiMinutes,
          roomLimit,
          staffUserLimit,
          concurrentAiCalls,
          analyticsHistory,
          overagePerMinuteInr,
        }) => ({
          name,
          monthlyPrice,
          monthlyPriceInr,
          aiMinutes,
          roomLimit,
          staffUserLimit,
          concurrentAiCalls,
          analyticsHistory,
          overagePerMinuteInr,
        }),
      ),
    ).toEqual([
      {
        name: "Essential",
        monthlyPrice: "₹4,999",
        monthlyPriceInr: 4_999,
        aiMinutes: 300,
        roomLimit: 30,
        staffUserLimit: 5,
        concurrentAiCalls: 1,
        analyticsHistory: "90 days",
        overagePerMinuteInr: 16,
      },
      {
        name: "Growth",
        monthlyPrice: "₹9,999",
        monthlyPriceInr: 9_999,
        aiMinutes: 700,
        roomLimit: 100,
        staffUserLimit: 15,
        concurrentAiCalls: 2,
        analyticsHistory: "12 months",
        overagePerMinuteInr: 15,
      },
      {
        name: "Professional",
        monthlyPrice: "₹19,999",
        monthlyPriceInr: 19_999,
        aiMinutes: 1_500,
        roomLimit: 250,
        staffUserLimit: 40,
        concurrentAiCalls: 4,
        analyticsHistory: "24 months",
        overagePerMinuteInr: 14,
      },
      {
        name: "Enterprise",
        monthlyPrice: "Custom",
        monthlyPriceInr: null,
        aiMinutes: null,
        roomLimit: null,
        staffUserLimit: null,
        concurrentAiCalls: null,
        analyticsHistory: "Custom",
        overagePerMinuteInr: null,
      },
    ]);

    expect(pricingPlans.every(({ hypothesis }) => hypothesis)).toBe(true);
    expect(
      pricingPlans.every(({ includesCoreFrontDesk }) => includesCoreFrontDesk),
    ).toBe(true);
    expect(claimSafeCopy.pricingDisclosure).toMatch(/hypotheses/i);
    expect(claimSafeCopy.pricingDisclosure).toMatch(/GST/i);
  });

  it("preserves the Founding Hotel pilot hypothesis exactly", () => {
    expect(foundingPilotHypothesis.price).toBe("₹4,999");
    expect(foundingPilotHypothesis.priceInr).toBe(4_999);
    expect(foundingPilotHypothesis.propertyLimit).toBe(1);
    expect(foundingPilotHypothesis.liveAiMinutes).toBe(150);
    expect(foundingPilotHypothesis.durationDays).toBe(14);
    expect(foundingPilotHypothesis.supervised).toBe(true);
    expect(foundingPilotHypothesis.disclosure).toMatch(/non-binding/i);
  });

  it("keeps deterministic authority and human recovery explicit", () => {
    expect(workflowSteps).toHaveLength(7);
    expect(workflowSteps.map(({ authority }) => authority)).toEqual([
      "Guest",
      "AI communication",
      "Deterministic backend",
      "AI communication",
      "StayZa messaging",
      "Verified provider event",
      "Deterministic backend",
    ]);
    expect(featureGroups.every(({ boundary }) => boundary.length > 20)).toBe(
      true,
    );
    expect(featureGroups.some(({ id }) => id === "human-recovery")).toBe(true);
    expect(claimSafeCopy.syntheticDemoLabel).toBe(
      "Synthetic demonstration — no live call, provider, payment, room, or booking.",
    );
  });

  it("provides useful FAQ, legal, and public-help summaries", () => {
    expect(frequentlyAskedQuestions.length).toBeGreaterThanOrEqual(8);
    expect(legalSummaries.privacy.summary).toMatch(/business-contact/i);
    expect(legalSummaries.privacy.summary).toMatch(/guest data/i);
    expect(legalSummaries.terms.summary).toMatch(/synthetic/i);
    expect(helpSummary.existingCustomer.summary).toMatch(/sign in/i);
    expect(helpSummary.manualContact.summary).toMatch(/disabled/i);
  });

  it("keeps published copy free of forbidden claims and emoji", () => {
    const publishedContent = stringsIn([
      claimSafeCopy,
      featureGroups,
      footerNavigation,
      foundingPilotHypothesis,
      frequentlyAskedQuestions,
      helpSummary,
      legalSummaries,
      pricingPlans,
      primaryNavigation,
      solutions,
      workflowSteps,
    ]).join("\n");
    const normalizedContent = publishedContent.toLocaleLowerCase("en-IN");

    for (const claim of forbiddenPublicClaims) {
      expect(
        normalizedContent.includes(claim.toLocaleLowerCase("en-IN")),
        `forbidden public claim: ${claim}`,
      ).toBe(false);
    }
    expect(publishedContent).not.toMatch(/\p{Extended_Pictographic}/u);
  });
});
