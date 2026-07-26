import { render, screen, waitFor } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { afterEach, describe, expect, it, vi } from "vitest";

import { PublicAnalytics } from "./public-analytics";

vi.mock("next/navigation", () => ({
  usePathname: () => "/pricing",
}));

const enabledConfig = {
  apiBaseUrl: "https://api.stayza.example",
  enabled: true,
} as const;

function response(body: unknown, status = 200) {
  return {
    json: vi.fn().mockResolvedValue(body),
    ok: status >= 200 && status < 300,
    status,
  } as unknown as Response;
}

afterEach(() => {
  document.cookie = "stayza_public_analytics=; Path=/; Max-Age=0; SameSite=Lax";
  vi.unstubAllGlobals();
});

describe("PublicAnalytics", () => {
  it("sends nothing before explicit consent and remains absent when disabled", async () => {
    const fetchMock = vi.fn<typeof fetch>();
    vi.stubGlobal("fetch", fetchMock);
    const { rerender } = render(<PublicAnalytics config={enabledConfig} />);

    expect(
      await screen.findByRole("complementary", {
        name: "Anonymous analytics preference",
      }),
    ).toBeVisible();
    expect(fetchMock).not.toHaveBeenCalled();

    rerender(<PublicAnalytics config={{ apiBaseUrl: null, enabled: false }} />);
    expect(
      screen.queryByRole("complementary", {
        name: "Anonymous analytics preference",
      }),
    ).not.toBeInTheDocument();
    expect(fetchMock).not.toHaveBeenCalled();
  });

  it("records only an allowlisted page view after opt-in", async () => {
    const fetchMock = vi
      .fn<typeof fetch>()
      .mockResolvedValueOnce(response({ csrf_token: "csrf-token" }))
      .mockResolvedValueOnce(response({ accepted: true }, 202));
    vi.stubGlobal("fetch", fetchMock);
    const user = userEvent.setup();

    render(<PublicAnalytics config={enabledConfig} />);
    await user.click(
      await screen.findByRole("button", {
        name: "Allow anonymous analytics",
      }),
    );

    await waitFor(() => expect(fetchMock).toHaveBeenCalledTimes(2));
    expect(document.cookie).toContain(
      "stayza_public_analytics=stayza-public-analytics-v1.granted",
    );
    const [requestUrl, requestInit] = fetchMock.mock.calls[1] ?? [];
    expect(requestUrl).toBe(
      "https://api.stayza.example/api/v1/public/analytics",
    );
    expect(JSON.parse(String(requestInit?.body))).toEqual({
      consent_given: true,
      consent_version: "stayza-public-analytics-v1",
      event_name: "page_view",
      route_path: "/pricing",
    });
  });

  it("persists refusal without calling the API", async () => {
    const fetchMock = vi.fn<typeof fetch>();
    vi.stubGlobal("fetch", fetchMock);
    const user = userEvent.setup();

    render(<PublicAnalytics config={enabledConfig} />);
    await user.click(await screen.findByRole("button", { name: "No thanks" }));

    expect(document.cookie).toContain(
      "stayza_public_analytics=stayza-public-analytics-v1.denied",
    );
    expect(fetchMock).not.toHaveBeenCalled();
    expect(
      screen.queryByRole("complementary", {
        name: "Anonymous analytics preference",
      }),
    ).not.toBeInTheDocument();
  });
});
