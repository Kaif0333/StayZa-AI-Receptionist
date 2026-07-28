import { StrictMode } from "react";
import { render, screen, waitFor } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { beforeEach, describe, expect, it, vi } from "vitest";

import { StayZaApiError } from "@stayza/api-client";

import { ResetPasswordForm } from "./reset-password-form";
import { VerifyAccount } from "./verify-account";

const apiMocks = vi.hoisted(() => ({
  describeAuthFailure: vi.fn(() => ({
    fieldErrors: {},
    messages: ["The link could not be completed."],
  })),
  request: vi.fn(),
}));

vi.mock("./api", () => ({
  authClient: { request: apiMocks.request },
  describeAuthFailure: apiMocks.describeAuthFailure,
}));

function deferred<T>() {
  let resolve!: (value: T) => void;
  let reject!: (reason?: unknown) => void;
  const promise = new Promise<T>((resolvePromise, rejectPromise) => {
    resolve = resolvePromise;
    reject = rejectPromise;
  });
  return { promise, reject, resolve };
}

function browserStorage() {
  return JSON.stringify({
    local: Object.entries(localStorage),
    session: Object.entries(sessionStorage),
  });
}

describe("sensitive recovery links", () => {
  beforeEach(() => {
    apiMocks.request.mockReset();
    apiMocks.describeAuthFailure.mockClear();
    localStorage.clear();
    sessionStorage.clear();
    window.history.replaceState(null, "", "/");
  });

  it("scrubs a verification token before the request completes and never signs in automatically", async () => {
    const verification = deferred<{
      data: { status: string };
      requestId: string;
      status: number;
      traceId: string;
    }>();
    apiMocks.request.mockReturnValueOnce(verification.promise);
    const token = "secret-verification-token-that-must-not-persist";
    const initialHistoryLength = window.history.length;
    window.history.replaceState(
      {
        as: `/verify?source=email#token=${token}`,
        nested: { token },
        url: `/verify?source=email#token=${token}`,
      },
      "",
      `/verify?source=email#token=${token}`,
    );

    render(
      <StrictMode>
        <VerifyAccount />
      </StrictMode>,
    );

    await waitFor(() => expect(apiMocks.request).toHaveBeenCalledTimes(1));
    expect(apiMocks.request).toHaveBeenCalledWith(
      "verify_api_v1_auth_verify_post",
      { body: { token } },
    );
    expect(window.location.pathname).toBe("/verify");
    expect(window.location.search).toBe("?source=email");
    expect(window.location.hash).toBe("");
    expect(window.history.length).toBe(initialHistoryLength);
    expect(JSON.stringify(window.history.state)).not.toContain(token);
    expect(document.body.textContent).not.toContain(token);
    expect(browserStorage()).not.toContain(token);

    verification.resolve({
      data: { status: "verified" },
      requestId: "request-id",
      status: 200,
      traceId: "trace-id",
    });

    expect(
      await screen.findByRole("link", { name: "Continue to sign in" }),
    ).toHaveAttribute("href", "/login");
    expect(window.location.pathname).toBe("/verify");
  });

  it("keeps a scrubbed verification token only in memory for a retryable network failure", async () => {
    const user = userEvent.setup();
    const token = "retryable-network-token-that-must-not-persist";
    window.history.replaceState(
      {
        as: `/verify?source=email#token=${token}`,
        nested: { token },
      },
      "",
      `/verify?source=email#token=${token}`,
    );
    apiMocks.request
      .mockRejectedValueOnce(new TypeError("Failed to fetch"))
      .mockResolvedValueOnce({
        data: { status: "verified" },
        requestId: "request-id",
        status: 200,
        traceId: "trace-id",
      });

    render(
      <StrictMode>
        <VerifyAccount />
      </StrictMode>,
    );

    const retry = await screen.findByRole("button", {
      name: "Try verification again",
    });
    expect(apiMocks.request).toHaveBeenNthCalledWith(
      1,
      "verify_api_v1_auth_verify_post",
      { body: { token } },
    );
    expect(window.location.href).not.toContain(token);
    expect(JSON.stringify(window.history.state)).not.toContain(token);
    expect(document.body.textContent).not.toContain(token);
    expect(browserStorage()).not.toContain(token);

    await user.click(retry);

    await waitFor(() => expect(apiMocks.request).toHaveBeenCalledTimes(2));
    expect(apiMocks.request).toHaveBeenNthCalledWith(
      2,
      "verify_api_v1_auth_verify_post",
      { body: { token } },
    );
    expect(
      await screen.findByRole("link", { name: "Continue to sign in" }),
    ).toHaveAttribute("href", "/login");
    expect(
      screen.queryByRole("button", { name: "Try verification again" }),
    ).not.toBeInTheDocument();
    expect(window.location.href).not.toContain(token);
    expect(JSON.stringify(window.history.state)).not.toContain(token);
    expect(document.body.textContent).not.toContain(token);
    expect(browserStorage()).not.toContain(token);
  });

  it("allows retrying a verification failure returned with a server status", async () => {
    const user = userEvent.setup();
    const token = "retryable-server-token-that-must-not-persist";
    window.history.replaceState(
      null,
      "",
      `/verify?source=email#token=${token}`,
    );
    apiMocks.request
      .mockRejectedValueOnce(
        new StayZaApiError(
          {
            code: "INTERNAL_ERROR",
            field_errors: [],
            message: "Verification is temporarily unavailable.",
            retryable: false,
            support_reference: "safe-reference",
          },
          {
            requestId: "request-id",
            status: 503,
            traceId: "trace-id",
          },
        ),
      )
      .mockResolvedValueOnce({
        data: { status: "verified" },
        requestId: "retry-request-id",
        status: 200,
        traceId: "retry-trace-id",
      });

    render(<VerifyAccount />);

    const retry = await screen.findByRole("button", {
      name: "Try verification again",
    });
    expect(document.body.textContent).not.toContain(token);
    expect(browserStorage()).not.toContain(token);

    await user.click(retry);

    await waitFor(() => expect(apiMocks.request).toHaveBeenCalledTimes(2));
    expect(apiMocks.request).toHaveBeenLastCalledWith(
      "verify_api_v1_auth_verify_post",
      { body: { token } },
    );
    expect(
      await screen.findByRole("link", { name: "Continue to sign in" }),
    ).toBeVisible();
  });

  it("does not retain or offer a retry for an invalid verification token", async () => {
    const token = "terminal-invalid-token-that-must-not-persist";
    window.history.replaceState(
      { nested: [token] },
      "",
      `/verify?source=email#token=${token}`,
    );
    apiMocks.request.mockRejectedValueOnce(
      new StayZaApiError(
        {
          code: "AUTH_VERIFICATION_INVALID",
          field_errors: [],
          message: "This verification link is invalid or expired.",
          retryable: false,
          support_reference: "",
        },
        {
          requestId: "request-id",
          status: 400,
          traceId: "trace-id",
        },
      ),
    );

    render(<VerifyAccount />);

    expect(
      await screen.findByText("The link could not be completed."),
    ).toBeVisible();
    expect(
      screen.queryByRole("button", { name: "Try verification again" }),
    ).not.toBeInTheDocument();
    expect(
      screen.getByRole("link", { name: "Continue to sign in" }),
    ).toHaveAttribute("href", "/login");
    expect(window.location.href).not.toContain(token);
    expect(JSON.stringify(window.history.state)).not.toContain(token);
    expect(document.body.textContent).not.toContain(token);
    expect(browserStorage()).not.toContain(token);
  });

  it("scrubs a reset token, submits it once, and offers a direct sign-in action after success", async () => {
    apiMocks.request.mockResolvedValueOnce({
      data: { status: "accepted" },
      requestId: "request-id",
      status: 202,
      traceId: "trace-id",
    });
    const user = userEvent.setup();
    const token = "secret-reset-token-that-must-not-persist";
    const initialHistoryLength = window.history.length;
    window.history.replaceState(
      {
        as: `/reset-password?source=email#token=${token}`,
        nested: [token],
        url: `/reset-password?source=email#token=${token}`,
      },
      "",
      `/reset-password?source=email#token=${token}`,
    );

    render(
      <StrictMode>
        <ResetPasswordForm />
      </StrictMode>,
    );

    const password = await screen.findByLabelText(/^Password/);
    expect(window.location.pathname).toBe("/reset-password");
    expect(window.location.search).toBe("?source=email");
    expect(window.location.hash).toBe("");
    expect(window.history.length).toBe(initialHistoryLength);
    expect(JSON.stringify(window.history.state)).not.toContain(token);
    expect(document.body.textContent).not.toContain(token);
    expect(browserStorage()).not.toContain(token);

    await user.type(password, "correct horse battery staple");
    await user.type(
      screen.getByLabelText(/^Confirm new password/),
      "correct horse battery staple",
    );
    await user.click(screen.getByRole("button", { name: "Update password" }));

    await waitFor(() => expect(apiMocks.request).toHaveBeenCalledTimes(1));
    expect(apiMocks.request).toHaveBeenCalledWith(
      "reset_password_api_v1_auth_reset_password_post",
      {
        body: {
          password: "correct horse battery staple",
          token,
        },
      },
    );
    expect(
      await screen.findByText(
        "Your password has been updated. You can now sign in.",
      ),
    ).toBeVisible();
    expect(
      screen.getByRole("link", { name: "Continue to sign in" }),
    ).toHaveAttribute("href", "/login");
    expect(screen.queryByLabelText(/^Password/)).not.toBeInTheDocument();
    expect(window.location.pathname).toBe("/reset-password");
    expect(browserStorage()).not.toContain(token);
  });

  it("does not call the API when a recovery link has no token", async () => {
    window.history.replaceState(null, "", "/reset-password?source=email");

    render(
      <StrictMode>
        <ResetPasswordForm />
      </StrictMode>,
    );

    expect(
      await screen.findByText(
        "This password reset link is incomplete or expired. Request a new link.",
      ),
    ).toBeVisible();
    expect(window.location.search).toBe("?source=email");
    expect(apiMocks.request).not.toHaveBeenCalled();
  });

  it("rejects and scrubs legacy query-string bearer tokens", async () => {
    const token = "query-token-that-must-never-be-consumed";
    window.history.replaceState(
      { as: `/reset-password?token=${token}`, nested: { token } },
      "",
      `/reset-password?token=${token}`,
    );

    render(
      <StrictMode>
        <ResetPasswordForm />
      </StrictMode>,
    );

    expect(
      await screen.findByText(
        "This password reset link is incomplete or expired. Request a new link.",
      ),
    ).toBeVisible();
    expect(window.location.search).toBe("");
    expect(JSON.stringify(window.history.state)).not.toContain(token);
    expect(apiMocks.request).not.toHaveBeenCalled();
  });
});
