"use client";

import { useSearchParams } from "next/navigation";
import { useState, type FormEvent } from "react";
import { ArrowLeft } from "lucide-react";

import { StayZaApiError } from "@stayza/api-client";
import { en } from "@stayza/i18n";
import {
  FormErrorSummary,
  PasswordField,
  SubmitButton,
  TextField,
  useHydrated,
} from "@stayza/ui";

import { authClient, describeAuthFailure, hotelDestination } from "./api";

export function LoginForm() {
  const hydrated = useHydrated();
  const searchParams = useSearchParams();
  const [fieldErrors, setFieldErrors] = useState<Record<string, string>>({});
  const [messages, setMessages] = useState<string[]>(
    searchParams.get("reason") === "expired" ? [en.auth.signIn.expired] : [],
  );
  const [pending, setPending] = useState(false);
  const [requiresMfa, setRequiresMfa] = useState(false);

  async function handleSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    if (pending) return;
    setPending(true);
    setMessages([]);
    setFieldErrors({});

    const form = new FormData(event.currentTarget);
    try {
      if (requiresMfa) {
        await authClient.request("mfa_verify_api_v1_auth_mfa_verify_post", {
          body: { code: String(form.get("code") ?? "") },
        });
      } else {
        await authClient.request("login_api_v1_auth_login_post", {
          body: {
            audience: "app",
            identifier: String(form.get("identifier") ?? ""),
            password: String(form.get("password") ?? ""),
          },
        });
      }
      window.location.assign(hotelDestination(searchParams.get("returnTo")));
    } catch (error) {
      if (
        !requiresMfa &&
        error instanceof StayZaApiError &&
        error.code === "AUTH_MFA_REQUIRED"
      ) {
        setRequiresMfa(true);
        return;
      }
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
      {requiresMfa ? (
        <>
          <div className="stayza-form-alert" role="status">
            <div>
              <strong>{en.auth.signIn.mfaTitle}</strong>
              <p>{en.auth.signIn.mfaDescription}</p>
            </div>
          </div>
          <TextField
            autoComplete="one-time-code"
            error={fieldErrors.code}
            hint={en.auth.verificationCodeHint}
            id="login-code"
            inputMode="numeric"
            label={en.auth.verificationCodeLabel}
            name="code"
            pattern="[0-9A-Za-z-]+"
            required
          />
          <button
            className="stayza-auth-back-button"
            onClick={() => {
              setRequiresMfa(false);
              setMessages([]);
              setFieldErrors({});
            }}
            type="button"
          >
            <ArrowLeft aria-hidden="true" size={17} />
            {en.auth.signIn.mfaUseAnotherAccount}
          </button>
        </>
      ) : (
        <>
          <TextField
            autoComplete="username"
            error={fieldErrors.identifier}
            hint={en.auth.identifierHint}
            id="login-identifier"
            label={en.auth.identifierLabel}
            name="identifier"
            required
          />
          <PasswordField
            autoComplete="current-password"
            error={fieldErrors.password}
            hideLabel={en.auth.hidePassword}
            id="login-password"
            label={en.auth.passwordLabel}
            name="password"
            required
            showLabel={en.auth.showPassword}
          />
          <a className="stayza-auth-inline-link" href="/forgot-password">
            {en.auth.signIn.forgot}
          </a>
        </>
      )}
      <SubmitButton
        disabled={!hydrated}
        idleLabel={requiresMfa ? en.auth.signIn.verify : en.auth.signIn.submit}
        pending={pending}
        pendingLabel={
          requiresMfa ? en.auth.signIn.verifying : en.auth.signIn.pending
        }
      />
    </form>
  );
}
