"use client";

import { useSearchParams } from "next/navigation";
import { useState, type FormEvent } from "react";

import { en } from "@stayza/i18n";
import {
  FormErrorSummary,
  FormStatus,
  PasswordField,
  SubmitButton,
  useHydrated,
} from "@stayza/ui";

import { authClient, describeAuthFailure } from "./api";

export function ResetPasswordForm() {
  const hydrated = useHydrated();
  const token = useSearchParams().get("token");
  const [fieldErrors, setFieldErrors] = useState<Record<string, string>>({});
  const [messages, setMessages] = useState<string[]>([]);
  const [pending, setPending] = useState(false);
  const [success, setSuccess] = useState(false);

  async function handleSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    if (pending || token === null) return;
    const formElement = event.currentTarget;
    setMessages([]);
    setFieldErrors({});
    setSuccess(false);
    const form = new FormData(formElement);
    const password = String(form.get("password") ?? "");
    if (password.length < 15) {
      setFieldErrors({ password: en.auth.passwordHint });
      setMessages([en.auth.passwordHint]);
      return;
    }
    if (password !== String(form.get("confirm_password") ?? "")) {
      setFieldErrors({ confirm_password: "The passwords do not match." });
      setMessages(["The passwords do not match."]);
      return;
    }

    setPending(true);
    try {
      await authClient.request(
        "reset_password_api_v1_auth_reset_password_post",
        {
          body: { password, token },
        },
      );
      formElement.reset();
      setSuccess(true);
    } catch (error) {
      const failure = describeAuthFailure(error);
      setMessages(failure.messages);
      setFieldErrors(failure.fieldErrors);
    } finally {
      setPending(false);
    }
  }

  if (token === null) {
    return <FormStatus message={en.auth.reset.missingToken} tone="error" />;
  }

  return (
    <form
      className="stayza-auth-form"
      method="post"
      noValidate
      onSubmit={handleSubmit}
    >
      <FormErrorSummary errors={messages} title={en.auth.errorTitle} />
      <FormStatus
        message={success ? en.auth.reset.success : undefined}
        tone="success"
      />
      <PasswordField
        autoComplete="new-password"
        error={fieldErrors.password}
        hideLabel={en.auth.hidePassword}
        hint={en.auth.passwordHint}
        id="reset-password"
        label={en.auth.passwordLabel}
        minLength={15}
        name="password"
        required
        showLabel={en.auth.showPassword}
      />
      <PasswordField
        autoComplete="new-password"
        error={fieldErrors.confirm_password}
        hideLabel={en.auth.hidePassword}
        id="reset-password-confirmation"
        label={en.auth.reset.confirmLabel}
        minLength={15}
        name="confirm_password"
        required
        showLabel={en.auth.showPassword}
      />
      <SubmitButton
        disabled={!hydrated}
        idleLabel={en.auth.reset.submit}
        pending={pending}
        pendingLabel={en.auth.reset.pending}
      />
    </form>
  );
}
