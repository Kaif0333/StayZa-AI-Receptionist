"use client";

import { useState, type FormEvent } from "react";

import { en } from "@stayza/i18n";
import {
  FormErrorSummary,
  FormStatus,
  PasswordField,
  SubmitButton,
  TextField,
  useHydrated,
} from "@stayza/ui";

import { authClient, describeAuthFailure } from "./api";

export function RegisterForm() {
  const hydrated = useHydrated();
  const [fieldErrors, setFieldErrors] = useState<Record<string, string>>({});
  const [messages, setMessages] = useState<string[]>([]);
  const [pending, setPending] = useState(false);
  const [success, setSuccess] = useState(false);

  async function handleSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    if (pending) return;
    const formElement = event.currentTarget;
    setFieldErrors({});
    setMessages([]);
    setSuccess(false);

    const form = new FormData(formElement);
    const email = String(form.get("email") ?? "").trim();
    const phone = String(form.get("phone") ?? "").trim();
    if (email === "" && phone === "") {
      setFieldErrors({
        email: en.auth.register.contactHint,
        phone: en.auth.register.contactHint,
      });
      setMessages([en.auth.register.contactHint]);
      return;
    }
    const password = String(form.get("password") ?? "");
    if (password.length < 15) {
      setFieldErrors({ password: en.auth.passwordHint });
      setMessages([en.auth.passwordHint]);
      return;
    }

    setPending(true);
    try {
      await authClient.request("register_api_v1_auth_register_post", {
        body: {
          email: email || null,
          organization_name: String(form.get("organization_name") ?? ""),
          password,
          phone: phone || null,
        },
      });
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

  return (
    <form
      className="stayza-auth-form"
      method="post"
      noValidate
      onSubmit={handleSubmit}
    >
      <FormErrorSummary errors={messages} title={en.auth.errorTitle} />
      <FormStatus
        message={success ? en.auth.register.success : undefined}
        tone="success"
      />
      <TextField
        autoComplete="organization"
        error={fieldErrors.organization_name}
        hint={en.auth.register.organizationHint}
        id="register-organization"
        label={en.auth.register.organizationLabel}
        name="organization_name"
        required
      />
      <div className="stayza-form-grid">
        <TextField
          autoComplete="email"
          error={fieldErrors.email}
          hint={en.auth.register.contactHint}
          id="register-email"
          label={en.auth.register.emailLabel}
          name="email"
          type="email"
        />
        <TextField
          autoComplete="tel"
          error={fieldErrors.phone}
          hint={en.auth.register.contactHint}
          id="register-phone"
          label={en.auth.register.phoneLabel}
          name="phone"
          type="tel"
        />
      </div>
      <PasswordField
        autoComplete="new-password"
        error={fieldErrors.password}
        hideLabel={en.auth.hidePassword}
        hint={en.auth.passwordHint}
        id="register-password"
        label={en.auth.passwordLabel}
        minLength={15}
        name="password"
        required
        showLabel={en.auth.showPassword}
      />
      <SubmitButton
        disabled={!hydrated}
        idleLabel={en.auth.register.submit}
        pending={pending}
        pendingLabel={en.auth.register.pending}
      />
    </form>
  );
}
