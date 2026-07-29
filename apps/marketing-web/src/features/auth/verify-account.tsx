"use client";

import { useCallback, useEffect, useRef, useState } from "react";

import { StayZaApiError } from "@stayza/api-client";
import { en } from "@stayza/i18n";
import { FoundationState, FormStatus } from "@stayza/ui";

import { authClient, describeAuthFailure } from "./api";
import { useSensitiveUrlToken } from "./use-sensitive-url-token";

type VerificationState = "error" | "loading" | "success";

function isRetryableVerificationFailure(error: unknown): boolean {
  if (!(error instanceof StayZaApiError)) return true;
  if (error.code === "AUTH_VERIFICATION_INVALID") return false;
  return error.retryable || error.status >= 500;
}

export function VerifyAccount() {
  const { clearToken, readToken, status } = useSensitiveUrlToken();
  const started = useRef(false);
  const verificationInFlight = useRef(false);
  const [message, setMessage] = useState(en.auth.verify.pending);
  const [retryAvailable, setRetryAvailable] = useState(false);
  const [state, setState] = useState<VerificationState>("loading");

  const verify = useCallback(async () => {
    if (verificationInFlight.current) return;
    const token = readToken();
    if (token === null) return;

    verificationInFlight.current = true;
    setMessage(en.auth.verify.pending);
    setRetryAvailable(false);
    setState("loading");

    try {
      await authClient.request("verify_api_v1_auth_verify_post", {
        body: { token },
      });
      clearToken();
      setMessage(en.auth.verify.success);
      setState("success");
    } catch (error: unknown) {
      const retryable = isRetryableVerificationFailure(error);
      if (!retryable) clearToken();
      setMessage(describeAuthFailure(error).messages[0]);
      setRetryAvailable(retryable);
      setState("error");
    } finally {
      verificationInFlight.current = false;
    }
  }, [clearToken, readToken]);

  useEffect(() => {
    if (status !== "present" || started.current) return;
    started.current = true;
    void verify();
  }, [status, verify]);

  if (status === "missing") {
    return (
      <div className="stayza-auth-form">
        <FormStatus message={en.auth.verify.missingToken} tone="error" />
        <a className="stayza-primary-button" href="/login">
          {en.auth.verify.signIn}
        </a>
      </div>
    );
  }

  return (
    <div className="stayza-auth-form">
      {state === "loading" ? (
        <FoundationState
          description={message}
          title={en.auth.verify.pending}
          tone="loading"
        />
      ) : (
        <>
          <FormStatus
            message={message}
            tone={state === "success" ? "success" : "error"}
          />
          {retryAvailable ? (
            <button
              className="stayza-primary-button"
              onClick={() => void verify()}
              type="button"
            >
              Try verification again
            </button>
          ) : (
            <a className="stayza-primary-button" href="/login">
              {en.auth.verify.signIn}
            </a>
          )}
        </>
      )}
    </div>
  );
}
