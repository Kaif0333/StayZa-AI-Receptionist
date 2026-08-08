import { render, screen, waitFor } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { beforeEach, describe, expect, it, vi } from "vitest";

import { RegisterForm } from "./register-form";

const apiMocks = vi.hoisted(() => ({
  describeAuthFailure: vi.fn(() => ({
    fieldErrors: {},
    messages: [
      "The account service is temporarily unavailable. Your details were not submitted. Keep this page open and try again.",
    ],
  })),
  request: vi.fn(),
}));

vi.mock("./api", () => ({
  authClient: { request: apiMocks.request },
  describeAuthFailure: apiMocks.describeAuthFailure,
}));

describe("RegisterForm", () => {
  beforeEach(() => {
    apiMocks.request.mockReset();
    apiMocks.describeAuthFailure.mockClear();
  });

  it("guides a hotel owner through two short steps and preserves their details", async () => {
    const user = userEvent.setup();
    render(<RegisterForm />);

    expect(screen.getByText("Step 1 of 2", { exact: true })).toBeVisible();
    expect(screen.queryByLabelText("Work email")).not.toBeInTheDocument();
    expect(screen.queryByLabelText("Mobile number")).not.toBeInTheDocument();
    expect(screen.getByLabelText(/^Work email address/)).toBeVisible();
    expect(
      screen.queryByLabelText(/^Mobile number for verification/),
    ).not.toBeInTheDocument();

    await user.type(
      screen.getByLabelText(/^Hotel or organization name/),
      "Janhvi Residency",
    );
    await user.type(
      screen.getByLabelText(/^Work email address/),
      "owner@janhvi.example",
    );
    await user.click(screen.getByRole("button", { name: "Continue securely" }));

    expect(screen.getByText("Step 2 of 2", { exact: true })).toBeVisible();
    expect(screen.getByText("Janhvi Residency")).toBeVisible();
    expect(screen.getByText("owner@janhvi.example")).toBeVisible();
    expect(screen.getByText(/No card or payment is requested/i)).toBeVisible();

    await user.click(screen.getByRole("button", { name: "Back" }));
    expect(screen.getByLabelText(/^Hotel or organization name/)).toHaveValue(
      "Janhvi Residency",
    );
    expect(screen.getByLabelText(/^Work email address/)).toHaveValue(
      "owner@janhvi.example",
    );
  });

  it("renders only the selected contact method and submits the exact API payload", async () => {
    apiMocks.request.mockResolvedValueOnce({
      data: { status: "accepted" },
      requestId: "request-id",
      status: 202,
      traceId: "trace-id",
    });
    const user = userEvent.setup();
    render(<RegisterForm phoneRegistrationEnabled />);

    await user.type(
      screen.getByLabelText(/^Hotel or organization name/),
      "Janhvi Residency",
    );
    await user.click(screen.getByLabelText("Mobile number"));
    expect(
      screen.queryByLabelText(/^Work email address/),
    ).not.toBeInTheDocument();
    await user.type(
      screen.getByLabelText(/^Mobile number for verification/),
      "+91 98765 43210",
    );
    await user.click(screen.getByRole("button", { name: "Continue securely" }));
    await user.type(
      screen.getByLabelText(/^Create a password/),
      "correct horse battery staple",
    );
    await user.click(screen.getByRole("button", { name: "Create account" }));

    await waitFor(() => expect(apiMocks.request).toHaveBeenCalledTimes(1));
    expect(apiMocks.request).toHaveBeenCalledWith(
      "register_api_v1_auth_register_post",
      {
        body: {
          email: null,
          organization_name: "Janhvi Residency",
          password: "correct horse battery staple",
          phone: "+91 98765 43210",
        },
      },
    );
    expect(
      await screen.findByRole("status", { name: "Account request received" }),
    ).toBeVisible();
    expect(
      screen.getByRole("link", { name: "I've verified — sign in" }),
    ).toHaveAttribute("href", "/login");
  });

  it("rejects a phone shape the API cannot canonicalize before asking for a password", async () => {
    const user = userEvent.setup();
    render(<RegisterForm phoneRegistrationEnabled />);

    await user.type(
      screen.getByLabelText(/^Hotel or organization name/),
      "Janhvi Residency",
    );
    await user.click(screen.getByLabelText("Mobile number"));
    await user.type(
      screen.getByLabelText(/^Mobile number for verification/),
      "+91 98765 43210 ext 5",
    );
    await user.click(screen.getByRole("button", { name: "Continue securely" }));

    expect(screen.getByText("Step 1 of 2", { exact: true })).toBeVisible();
    expect(
      screen.getByLabelText(/^Mobile number for verification/),
    ).toHaveAccessibleDescription(
      /Enter a valid mobile number with country code/i,
    );
    expect(apiMocks.request).not.toHaveBeenCalled();
  });

  it("keeps account details available after a network failure", async () => {
    apiMocks.request.mockRejectedValueOnce(new TypeError("network failure"));
    const user = userEvent.setup();
    render(<RegisterForm />);

    await user.type(
      screen.getByLabelText(/^Hotel or organization name/),
      "Janhvi Residency",
    );
    await user.type(
      screen.getByLabelText(/^Work email address/),
      "owner@janhvi.example",
    );
    await user.click(screen.getByRole("button", { name: "Continue securely" }));
    await user.type(
      screen.getByLabelText(/^Create a password/),
      "correct horse battery staple",
    );
    await user.click(screen.getByRole("button", { name: "Create account" }));

    expect(
      await screen.findByText(/Your details were not submitted/i),
    ).toBeVisible();
    expect(screen.getByLabelText(/^Create a password/)).toHaveValue(
      "correct horse battery staple",
    );
    expect(screen.getByText("Janhvi Residency")).toBeVisible();
  });

  it("submits an email-only payload when phone registration is unavailable", async () => {
    apiMocks.request.mockResolvedValueOnce({
      data: { status: "accepted" },
      requestId: "request-id",
      status: 202,
      traceId: "trace-id",
    });
    const user = userEvent.setup();
    render(<RegisterForm />);

    expect(screen.queryByLabelText("Mobile number")).not.toBeInTheDocument();
    expect(
      screen.queryByLabelText(/^Mobile number for verification/),
    ).not.toBeInTheDocument();
    await user.type(
      screen.getByLabelText(/^Hotel or organization name/),
      "Janhvi Residency",
    );
    await user.type(
      screen.getByLabelText(/^Work email address/),
      "owner@janhvi.example",
    );
    await user.click(screen.getByRole("button", { name: "Continue securely" }));
    await user.type(
      screen.getByLabelText(/^Create a password/),
      "correct horse battery staple",
    );
    await user.click(screen.getByRole("button", { name: "Create account" }));

    await waitFor(() => expect(apiMocks.request).toHaveBeenCalledTimes(1));
    expect(apiMocks.request).toHaveBeenCalledWith(
      "register_api_v1_auth_register_post",
      {
        body: {
          email: "owner@janhvi.example",
          organization_name: "Janhvi Residency",
          password: "correct horse battery staple",
          phone: null,
        },
      },
    );
  });

  it("requests a fresh verification message without revealing account state", async () => {
    apiMocks.request
      .mockResolvedValueOnce({
        data: { status: "accepted" },
        requestId: "register-request",
        status: 202,
        traceId: "register-trace",
      })
      .mockResolvedValueOnce({
        data: {
          message:
            "If the account still needs verification, new instructions will be sent.",
          status: "accepted",
        },
        requestId: "resend-request",
        status: 202,
        traceId: "resend-trace",
      });
    const user = userEvent.setup();
    render(<RegisterForm />);

    await user.type(
      screen.getByLabelText(/^Hotel or organization name/),
      "Janhvi Residency",
    );
    await user.type(
      screen.getByLabelText(/^Work email address/),
      "owner@janhvi.example",
    );
    await user.click(screen.getByRole("button", { name: "Continue securely" }));
    await user.type(
      screen.getByLabelText(/^Create a password/),
      "correct horse battery staple",
    );
    await user.click(screen.getByRole("button", { name: "Create account" }));
    await user.click(
      await screen.findByRole("button", {
        name: "Send a new verification message",
      }),
    );

    await waitFor(() => expect(apiMocks.request).toHaveBeenCalledTimes(2));
    expect(apiMocks.request).toHaveBeenLastCalledWith(
      "resend_verification_api_v1_auth_verification_resend_post",
      { body: { identifier: "owner@janhvi.example" } },
    );
    expect(
      await screen.findByText(
        "If the account still needs verification, new instructions will be sent.",
      ),
    ).toBeVisible();
  });

  it("returns to hotel details when the API rejects the chosen contact", async () => {
    apiMocks.request.mockRejectedValueOnce(new Error("invalid contact"));
    apiMocks.describeAuthFailure.mockReturnValueOnce({
      fieldErrors: { email: "Enter a valid work email address." },
      messages: ["Enter a valid work email address."],
    });
    const user = userEvent.setup();
    render(<RegisterForm />);

    await user.type(
      screen.getByLabelText(/^Hotel or organization name/),
      "Janhvi Residency",
    );
    await user.type(
      screen.getByLabelText(/^Work email address/),
      "owner@janhvi.example",
    );
    await user.click(screen.getByRole("button", { name: "Continue securely" }));
    await user.type(
      screen.getByLabelText(/^Create a password/),
      "correct horse battery staple",
    );
    await user.click(screen.getByRole("button", { name: "Create account" }));

    expect(
      await screen.findByText("Step 1 of 2", { exact: true }),
    ).toBeVisible();
    expect(
      screen.getByLabelText(/^Work email address/),
    ).toHaveAccessibleDescription(/Enter a valid work email address/);
  });
});
