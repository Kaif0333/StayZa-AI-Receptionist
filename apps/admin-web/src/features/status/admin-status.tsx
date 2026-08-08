"use client";

import Image from "next/image";
import { useEffect, useState } from "react";

import type { SessionView } from "@stayza/api-client";
import { appIcon } from "@stayza/brand";
import { en } from "@stayza/i18n";
import { FoundationState, ProtectedShell } from "@stayza/ui";

import { adminClient, isAdminSessionFailure } from "../auth/api";

const adminNavigation = [
  { href: "/status", icon: "security", label: "Security status" },
] as const;

function adminSignIn(reason?: string) {
  const login = new URL("/login", window.location.origin);
  if (reason !== undefined) login.searchParams.set("reason", reason);
  window.location.replace(login.toString());
}

export function AdminStatus() {
  const [error, setError] = useState(false);
  const [session, setSession] = useState<SessionView>();

  useEffect(() => {
    let active = true;
    void adminClient
      .request("current_admin_session_api_v1_auth_admin_session_get", {})
      .then((response) => {
        if (active) setSession(response.data);
      })
      .catch((caught: unknown) => {
        if (isAdminSessionFailure(caught)) adminSignIn("expired");
        else if (active) setError(true);
      });
    return () => {
      active = false;
    };
  }, []);

  async function signOut() {
    try {
      await adminClient.request("logout_api_v1_auth_logout_post", {
        body: { audience: "admin" },
      });
    } finally {
      adminSignIn();
    }
  }

  if (session === undefined) {
    return (
      <main className="stayza-standalone-state">
        <FoundationState
          action={error ? <a href="/status">Try again</a> : undefined}
          description={
            error
              ? "Check your connection and try again. No admin data was loaded."
              : "StayZa is validating the separate admin session and MFA level."
          }
          title={error ? "Admin status unavailable" : "Checking admin access"}
          tone={error ? "error" : "loading"}
        />
      </main>
    );
  }

  return (
    <ProtectedShell
      activeHref="/status"
      brand={<Image alt="" src={appIcon} priority />}
      navItems={adminNavigation}
      productName={en.adminAuth.productName}
      sessionSummary={
        <p>
          Restricted admin audience
          <br />
          MFA: {session.mfa_level}
        </p>
      }
      skipLabel="Skip to admin status"
    >
      <header className="stayza-page-heading">
        <div>
          <h1>{en.adminAuth.status.title}</h1>
          <p>{en.adminAuth.status.description}</p>
        </div>
        <button
          className="stayza-secondary-button"
          onClick={() => void signOut()}
          type="button"
        >
          {en.adminAuth.status.signOut}
        </button>
      </header>
      <div className="stayza-foundation-grid">
        <section className="stayza-foundation-card">
          <span className="stayza-status-badge stayza-status-badge--success">
            Active
          </span>
          <h2>{en.adminAuth.status.session}</h2>
          <p>Separate {session.audience} audience session.</p>
        </section>
        <section className="stayza-foundation-card">
          <span className="stayza-status-badge stayza-status-badge--success">
            Required
          </span>
          <h2>{en.adminAuth.status.mfa}</h2>
          <p>{session.mfa_level}</p>
        </section>
        <section className="stayza-foundation-card">
          <span className="stayza-status-badge">
            Scoped support grant required
          </span>
          <h2>{en.adminAuth.status.boundary}</h2>
          <p>{en.adminAuth.status.boundaryValue}</p>
        </section>
      </div>
    </ProtectedShell>
  );
}
