"use client";

import { useSearchParams } from "next/navigation";
import { useEffect, useRef, useState } from "react";

import { en } from "@stayza/i18n";
import { FoundationState, FormStatus } from "@stayza/ui";

import { authClient, describeAuthFailure } from "./api";

type VerificationState = "error" | "loading" | "success";

export function VerifyAccount() {
  const token = useSearchParams().get("token");
  const started = useRef(false);
  const [message, setMessage] = useState(
    token === null ? en.auth.verify.missingToken : en.auth.verify.pending,
  );
  const [state, setState] = useState<VerificationState>(
    token === null ? "error" : "loading",
  );

  useEffect(() => {
    if (token === null || started.current) return;
    started.current = true;
    void authClient
      .request("verify_api_v1_auth_verify_post", { body: { token } })
      .then(() => {
        setMessage(en.auth.verify.success);
        setState("success");
      })
      .catch((error: unknown) => {
        setMessage(describeAuthFailure(error).messages[0]);
        setState("error");
      });
  }, [token]);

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
