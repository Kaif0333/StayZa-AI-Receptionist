"use client";

import { useState } from "react";

import { en } from "@stayza/i18n";

import { hotelClient } from "../../../features/workspace/api";
import { useWorkspace } from "../../../features/workspace/workspace-provider";

function formatDate(value: string): string {
  return new Intl.DateTimeFormat("en-IN", {
    dateStyle: "medium",
    timeStyle: "short",
  }).format(new Date(value));
}

export default function AccountPage() {
  const { session } = useWorkspace();
  const [pending, setPending] = useState(false);

  async function signOut() {
    if (pending) return;
    setPending(true);
    try {
      await hotelClient.request("logout_api_v1_auth_logout_post", {
        body: { audience: "app" },
      });
    } finally {
      const marketing =
        process.env.NEXT_PUBLIC_STAYZA_MARKETING_URL ?? "http://localhost:3000";
      window.location.replace(`${marketing}/login`);
    }
  }

  return (
    <>
      <header className="stayza-page-heading">
        <div>
          <h1>{en.hotelFoundation.account.title}</h1>
          <p>{en.hotelFoundation.account.description}</p>
        </div>
        <button
          className="stayza-secondary-button"
          disabled={pending}
          onClick={() => void signOut()}
          type="button"
        >
          {pending
            ? en.hotelFoundation.account.signingOut
            : en.hotelFoundation.account.signOut}
        </button>
      </header>
      <section
        className="stayza-data-panel"
        aria-label="Current session details"
      >
        <dl className="stayza-detail-list">
          <div>
            <dt>Session audience</dt>
            <dd>
              {session.audience === "app"
                ? "Hotel workspace"
                : session.audience}
            </dd>
          </div>
          <div>
            <dt>Multi-factor level</dt>
            <dd>{session.mfa_level}</dd>
          </div>
          <div>
            <dt>Last checked</dt>
            <dd>{formatDate(session.last_seen_at)}</dd>
          </div>
          <div>
            <dt>Session expires</dt>
            <dd>{formatDate(session.absolute_expires_at)}</dd>
          </div>
        </dl>
      </section>
    </>
  );
}
