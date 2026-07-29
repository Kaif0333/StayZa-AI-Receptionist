"use client";

import { useState, type FormEvent } from "react";

import { en } from "@stayza/i18n";
import {
  FormErrorSummary,
  FormStatus,
  SubmitButton,
  TextField,
  useHydrated,
} from "@stayza/ui";

import { authClient, describeAuthFailure } from "./api";

export function ForgotPasswordForm() {
  const hydrated = useHydrated();
  const [fieldError, setFieldError] = useState<string>();
  const [messages, setMessages] = useState<string[]>([]);
  const [pending, setPending] = useState(false);
  const [success, setSuccess] = useState(false);

  async function handleSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    if (pending) return;
    setFieldError(undefined);
    setMessages([]);
    setSuccess(false);
    setPending(true);
    const form = new FormData(event.currentTarget);
    try {
      await authClient.request(
        "forgot_password_api_v1_auth_forgot_password_post",
        {
          body: { identifier: String(form.get("identifier") ?? "") },
        },
      );
      setSuccess(true);
    } catch (error) {
      const failure = describeAuthFailure(error);
      setMessages(failure.messages);
      setFieldError(failure.fieldErrors.identifier);
    } finally {
      setPending(false);
    }
  }

  if (success) {
    return (
      <div className="stayza-auth-form">
        <FormStatus message={en.auth.forgot.success} tone="success" />
        <a className="stayza-primary-button" href="/login">
          {en.auth.forgot.successSignIn}
        </a>
        <button
          className="stayza-secondary-button"
          onClick={() => setSuccess(false)}
          type="button"
        >
          {en.auth.forgot.successRetry}
        </button>
      </div>
    );
  }

  return (
    <form
      className="stayza-auth-form"
      method="post"
      noValidate
      onSubmit={handleSubmit}
    >
      <FormErrorSummary errors={messages} title={en.auth.errorTitle} />
      <TextField
        autoComplete="username"
        error={fieldError}
        hint={en.auth.identifierHint}
        id="forgot-identifier"
        label={en.auth.identifierLabel}
        name="identifier"
        required
      />
      <SubmitButton
        disabled={!hydrated}
        idleLabel={en.auth.forgot.submit}
        pending={pending}
        pendingLabel={en.auth.forgot.pending}
      />
    </form>
  );
}
