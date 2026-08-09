import { render, screen, waitFor } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { afterEach, describe, expect, it, vi } from "vitest";

import { BusinessLeadForm } from "./business-lead-form";

const enabledConfig = {
  apiBaseUrl: "https://api.stayza.example",
  contactEmail: "founders@stayza.example",
  enabled: true,
} as const;

function jsonResponse(body: unknown, status = 200) {
  return {
    json: vi.fn().mockResolvedValue(body),
    ok: status >= 200 && status < 300,
    status,
  } as unknown as Response;
}

async function completeRequiredFields(
  user: ReturnType<typeof userEvent.setup>,
) {
  await user.type(screen.getByLabelText("Your name"), "Aarav Mehta");
  await user.type(
    screen.getByLabelText("Work email"),
    "aarav@sample-hotel.example",
  );
  await user.type(screen.getByLabelText("Business phone"), "+91 98765 43210");
  await user.type(screen.getByLabelText("Property name"), "Sample Palm Hotel");
  await user.type(
    screen.getByLabelText("City and state"),
    "Mangaluru, Karnataka",
  );
  await user.selectOptions(screen.getByLabelText("Property type"), "hotel");
  await user.selectOptions(
    screen.getByLabelText("Approximate room count"),
    "31_50",
  );
  await user.selectOptions(
    screen.getByLabelText("Where enquiries arrive today"),
    "mixed",
  );
  await user.selectOptions(
    screen.getByLabelText("How should we contact you?"),
    "email",
  );
  await user.type(
    screen.getByLabelText("What would you like StayZa to understand?"),
    "We want to understand how missed evening enquiries could be handled.",
  );
  await user.click(
    screen.getByRole("checkbox", { name: /I agree that StayZa may use/i }),
  );
}

afterEach(() => {
  vi.unstubAllGlobals();
});

describe("BusinessLeadForm", () => {
  it("fails closed without rendering data-entry fields when intake is disabled", () => {
    render(
      <BusinessLeadForm
        config={{ ...enabledConfig, apiBaseUrl: null, enabled: false }}
        leadType="demo"
      />,
    );

    expect(screen.queryByRole("form")).not.toBeInTheDocument();
    expect(
      screen.getByRole("heading", { name: "Online requests are paused" }),
    ).toBeVisible();
    expect(
      screen.getByRole("link", { name: /Email the StayZa team/i }),
    ).toHaveAttribute("href", expect.stringMatching(/^mailto:/));
    expect(
      screen.queryByText(/NEXT_PUBLIC|environment/i),
    ).not.toBeInTheDocument();
  });

  it("fetches a CSRF token, submits the exact business payload, and clears data on success", async () => {
    const fetchMock = vi
      .fn<typeof fetch>()
      .mockResolvedValueOnce(
        jsonResponse({ csrf_token: "csrf-test-token", expires_in: 900 }),
      )
      .mockResolvedValueOnce(
        jsonResponse(
          {
            accepted: true,
            message:
              "Thanks. If your property is a fit, the StayZa team will follow up.",
          },
          202,
        ),
      );
    vi.stubGlobal("fetch", fetchMock);
    const user = userEvent.setup();

    render(<BusinessLeadForm config={enabledConfig} leadType="demo" />);
    await completeRequiredFields(user);
    const submit = screen.getByRole("button", {
      name: "Request a guided demo",
    });
    await waitFor(() => expect(submit).toBeEnabled());
    await user.click(submit);

    await expect(
      screen.findByRole("status", { name: "Request received" }),
    ).resolves.toBeVisible();
    expect(fetchMock).toHaveBeenCalledTimes(2);
    expect(fetchMock.mock.calls[0]?.[0]).toBe(
      "https://api.stayza.example/api/v1/security/csrf",
    );
    expect(fetchMock.mock.calls[0]?.[1]).toMatchObject({
      credentials: "include",
      method: "GET",
    });

    const [requestUrl, requestInit] = fetchMock.mock.calls[1] ?? [];
    expect(requestUrl).toBe("https://api.stayza.example/api/v1/public/leads");
    expect(requestInit).toMatchObject({
      credentials: "include",
      method: "POST",
    });
    const headers = new Headers(requestInit?.headers);
    expect(headers.get("X-CSRF-Token")).toBe("csrf-test-token");
    expect(headers.get("Idempotency-Key")).toMatch(
      /^[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$/i,
    );
    expect(JSON.parse(String(requestInit?.body))).toEqual({
      business_need:
        "We want to understand how missed evening enquiries could be handled.",
      business_phone: "+91 98765 43210",
      city_state: "Mangaluru, Karnataka",
      consent_given: true,
      consent_version: "stayza-business-contact-v1",
      contact_name: "Aarav Mehta",
      current_enquiry_channel: "mixed",
      lead_type: "demo",
      preferred_contact_method: "email",
      property_name: "Sample Palm Hotel",
      property_type: "hotel",
      purpose: "guided_demo_request",
      room_count_band: "31_50",
      website: "",
      work_email: "aarav@sample-hotel.example",
    });
    expect(screen.getByLabelText("Your name")).toHaveValue("");
    expect(screen.getByLabelText("Work email")).toHaveValue("");
    expect(
      screen.getByRole("checkbox", { name: /I agree that StayZa may use/i }),
    ).not.toBeChecked();
  }, 15_000);

  it("shows a generic accessible error and guards against a pending double-submit", async () => {
    let resolvePost: ((response: Response) => void) | undefined;
    const fetchMock = vi
      .fn<typeof fetch>()
      .mockResolvedValueOnce(
        jsonResponse({ csrf_token: "csrf-test-token", expires_in: 900 }),
      )
      .mockImplementationOnce(
        () =>
          new Promise<Response>((resolve) => {
            resolvePost = resolve;
          }),
      );
    vi.stubGlobal("fetch", fetchMock);
    const user = userEvent.setup();

    render(
      <BusinessLeadForm config={enabledConfig} leadType="founding_hotel" />,
    );
    await completeRequiredFields(user);
    const submit = screen.getByRole("button", {
      name: "Request a founding-hotel conversation",
    });
    await waitFor(() => expect(submit).toBeEnabled());
    await user.click(submit);
    await waitFor(() => expect(submit).toBeDisabled());
    await user.click(submit);
    expect(fetchMock).toHaveBeenCalledTimes(2);

    resolvePost?.(
      jsonResponse({ error: { code: "LEAD_INTAKE_UNAVAILABLE" } }, 503),
    );
    await expect(
      screen.findByRole("alert", { name: "Request not sent" }),
    ).resolves.toHaveTextContent(/could not send your request/i);
    expect(screen.getByLabelText("Your name")).toHaveValue("Aarav Mehta");
  }, 15_000);

  it("requires consent, supports keyboard submission, and never writes form data to browser storage", async () => {
    const fetchMock = vi
      .fn<typeof fetch>()
      .mockResolvedValueOnce(
        jsonResponse({ csrf_token: "csrf-test-token", expires_in: 900 }),
      )
      .mockResolvedValueOnce(jsonResponse({ accepted: true }, 202));
    vi.stubGlobal("fetch", fetchMock);
    const localStorageSpy = vi.spyOn(Storage.prototype, "setItem");
    const user = userEvent.setup();

    const { unmount } = render(
      <BusinessLeadForm config={enabledConfig} leadType="demo" />,
    );
    const submit = screen.getByRole("button", {
      name: "Request a guided demo",
    });
    expect(submit).toBeDisabled();

    await completeRequiredFields(user);
    await waitFor(() => expect(submit).toBeEnabled());
    submit.focus();
    await user.keyboard("{Enter}");
    await screen.findByRole("status", { name: "Request received" });

    expect(fetchMock).toHaveBeenCalledTimes(2);
    expect(localStorageSpy).not.toHaveBeenCalled();
    unmount();

    render(<BusinessLeadForm config={enabledConfig} leadType="demo" />);
    expect(screen.getByLabelText("Your name")).toHaveValue("");
  }, 15_000);
});
