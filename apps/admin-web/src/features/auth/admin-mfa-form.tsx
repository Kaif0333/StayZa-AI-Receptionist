"use client";

import { useSearchParams } from "next/navigation";
import { useState, type FormEvent } from "react";

import { en } from "@stayza/i18n";
import {
  FormErrorSummary,
  SubmitButton,
  TextField,
  useHydrated,
} from "@stayza/ui";

import { adminClient, adminErrorMessage } from "./api";

export function AdminMfaForm() {
  const hydrated = useHydrated();
  const challengeIssued = useSearchParams().get("challenge") === "issued";
  const [errors, setErrors] = useState<string[]>(
    challengeIssued ? [] : [en.adminAuth.mfa.missingChallenge],
  );
  const [pending, setPending] = useState(false);

  async function handleSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    if (pending || !challengeIssued) return;
    setErrors([]);
    setPending(true);
    const form = new FormData(event.currentTarget);
    try {
      await adminClient.request("mfa_verify_api_v1_auth_mfa_verify_post", {
        body: { code: String(form.get("code") ?? "") },
      });
      window.location.assign("/status");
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
        autoComplete="one-time-code"
        hint={en.auth.verificationCodeHint}
        id="admin-mfa-code"
        inputMode="numeric"
        label={en.auth.verificationCodeLabel}
        name="code"
        pattern="[0-9A-Za-z-]+"
        required
      />
      <SubmitButton
        disabled={!challengeIssued || !hydrated}
        idleLabel={en.adminAuth.mfa.submit}
        pending={pending}
        pendingLabel={en.adminAuth.mfa.pending}
      />
      {!challengeIssued ? (
        <a className="stayza-auth-inline-link" href="/login">
          Return to admin sign in
        </a>
      ) : null}
    </form>
  );
}
