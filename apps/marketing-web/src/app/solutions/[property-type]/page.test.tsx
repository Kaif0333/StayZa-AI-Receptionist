import { beforeEach, describe, expect, it, vi } from "vitest";

const { notFound } = vi.hoisted(() => ({
  notFound: vi.fn(() => {
    throw new Error("NEXT_NOT_FOUND");
  }),
}));

vi.mock("next/navigation", () => ({ notFound }));

import SolutionPage, {
  dynamicParams,
  generateMetadata,
  generateStaticParams,
} from "./page";

describe("solution route allowlist", () => {
  beforeEach(() => {
    notFound.mockClear();
  });

  it("prevents runtime generation outside the approved slug allowlist", () => {
    expect(dynamicParams).toBe(false);
    expect(generateStaticParams()).toEqual([
      { "property-type": "hotels" },
      { "property-type": "villas" },
      { "property-type": "lodges" },
      { "property-type": "hostels" },
      { "property-type": "pgs" },
      { "property-type": "resorts" },
      { "property-type": "service-apartments" },
    ]);
  });

  it.each(["unknown", "hotels-extra", "HOTELS"])(
    "returns the not-found boundary for unsupported slug %s",
    async (propertyType) => {
      await expect(
        SolutionPage({
          params: Promise.resolve({ "property-type": propertyType }),
        }),
      ).rejects.toThrow("NEXT_NOT_FOUND");
      expect(notFound).toHaveBeenCalledOnce();
    },
  );

  it("marks metadata for an unsupported slug as non-indexable", async () => {
    const metadata = await generateMetadata({
      params: Promise.resolve({ "property-type": "unknown" }),
    });

    expect(metadata.robots).toMatchObject({ index: false, follow: false });
    expect(metadata.alternates).toBeUndefined();
  });
});
