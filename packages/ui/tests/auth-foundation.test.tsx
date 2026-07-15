import "@testing-library/jest-dom/vitest";

import { render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { createRef } from "react";
import { describe, expect, it } from "vitest";

import {
  FormErrorSummary,
  FormStatus,
  PasswordField,
  PermissionState,
  SubmitButton,
  TextField,
} from "../src/index";

describe("accessible authentication foundation", () => {
  it("keeps a persistent label and binds instructions and errors", () => {
    render(
      <TextField
        error="Enter your email or phone."
        hint="Use the contact detail linked to your StayZa account."
        id="identifier"
        label="Email or phone"
        name="identifier"
      />,
    );

    const field = screen.getByRole("textbox", { name: "Email or phone" });
    expect(field).toHaveAttribute("aria-invalid", "true");
    expect(field).toHaveAccessibleDescription(
      "Use the contact detail linked to your StayZa account. Enter your email or phone.",
    );
  });

  it("moves focus to a form error summary", () => {
    const summary = createRef<HTMLDivElement>();
    render(
      <FormErrorSummary
        errors={["Enter your password.", "Check the highlighted fields."]}
        ref={summary}
        title="We could not continue"
      />,
    );

    expect(summary.current).toHaveFocus();
    expect(screen.getByRole("alert")).toHaveTextContent(
      "Check the highlighted fields.",
    );
  });

  it("toggles password visibility with an explicit control", async () => {
    const user = userEvent.setup();
    render(
      <PasswordField
        hint="Use at least 15 characters."
        id="password"
        label="Password"
        name="password"
      />,
    );

    const field = screen.getByLabelText("Password");
    expect(field).toHaveAttribute("type", "password");
    await user.click(screen.getByRole("button", { name: "Show password" }));
    expect(field).toHaveAttribute("type", "text");
    expect(screen.getByRole("button", { name: "Hide password" })).toBeVisible();
  });

  it("announces status and prevents repeated submission", () => {
    render(
      <>
        <FormStatus message="Your request was received." tone="success" />
        <SubmitButton idleLabel="Continue" pending pendingLabel="Checking…" />
      </>,
    );

    expect(screen.getByRole("status")).toHaveTextContent(
      "Your request was received.",
    );
    expect(screen.getByRole("button", { name: "Checking…" })).toBeDisabled();
  });

  it("renders a plain-language permission state with a recovery action", () => {
    render(
      <PermissionState
        action={<a href="/overview">Return to overview</a>}
        description="Your StayZa role does not include this page."
        title="You do not have access"
      />,
    );

    expect(
      screen.getByRole("heading", { name: "You do not have access" }),
    ).toBeVisible();
    expect(
      screen.getByRole("link", { name: "Return to overview" }),
    ).toHaveAttribute("href", "/overview");
  });
});
