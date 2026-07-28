"use client";

import { useEffect, useRef, useState } from "react";

import { en } from "@stayza/i18n";
import { FoundationState, FormStatus } from "@stayza/ui";

import { authClient, describeAuthFailure } from "./api";
import { useSensitiveUrlToken } from "./use-sensitive-url-token";

type VerificationState = "error" | "loading" | "success";

export function VerifyAccount() {
  const { clearToken, readToken, status } = useSensitiveUrlToken();
  const started = useRef(false);
  const [message, setMessage] = useState(en.auth.verify.pending);
  const [state, setState] = useState<VerificationState>("loading");

  useEffect(() => {
    if (status !== "present" || started.current) return;
    started.current = true;
    const token = readToken();
    if (token === null) return;

    void authClient
      .request("verify_api_v1_auth_verify_post", { body: { token } })
      .then(() => {
        setMessage(en.auth.verify.success);
        setState("success");
      })
      .catch((error: unknown) => {
        setMessage(describeAuthFailure(error).messages[0]);
        setState("error");
      })
      .finally(clearToken);
  }, [clearToken, readToken, status]);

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
          <a className="stayza-primary-button" href="/login">
            {en.auth.verify.signIn}
          </a>
        </>
      )}
    </div>
  );
}
