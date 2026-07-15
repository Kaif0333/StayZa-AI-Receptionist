"use client";

import { useState, type FormEvent } from "react";

import { en } from "@stayza/i18n";
import {
  FormErrorSummary,
  PasswordField,
  SubmitButton,
  TextField,
  useHydrated,
} from "@stayza/ui";

import { adminClient, adminErrorMessage } from "./api";

export function AdminLoginForm() {
  const hydrated = useHydrated();
  const [errors, setErrors] = useState<string[]>([]);
  const [pending, setPending] = useState(false);

  async function handleSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    if (pending) return;
    setErrors([]);
    setPending(true);
    const form = new FormData(event.currentTarget);
    try {
      await adminClient.request(
        "mfa_challenge_api_v1_auth_mfa_challenge_post",
        {
          body: {
            audience: "admin",
            identifier: String(form.get("identifier") ?? ""),
            password: String(form.get("password") ?? ""),
          },
        },
      );
      window.location.assign("/mfa?challenge=issued");
    } catch (error) {
      setErrors([adminErrorMessage(error)]);
    } finally {
      setPending(false);
    }
  }

  return (
    <form
      className="stayza-auth-form"
      method="post"
      noValidate
      onSubmit={handleSubmit}
    >
      <FormErrorSummary errors={errors} title={en.auth.errorTitle} />
      <TextField
        autoComplete="username"
        hint={en.auth.identifierHint}
        id="admin-identifier"
        label={en.auth.identifierLabel}
        name="identifier"
        required
      />
      <PasswordField
        autoComplete="current-password"
        hideLabel={en.auth.hidePassword}
        id="admin-password"
        label={en.auth.passwordLabel}
        name="password"
        required
        showLabel={en.auth.showPassword}
      />
      <SubmitButton
        disabled={!hydrated}
        idleLabel={en.adminAuth.login.submit}
        pending={pending}
        pendingLabel={en.adminAuth.login.pending}
      />
    </form>
  );
}
