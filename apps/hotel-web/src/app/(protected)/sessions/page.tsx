"use client";

import { useCallback, useEffect, useState } from "react";

import type { SessionView } from "@stayza/api-client";
import { en } from "@stayza/i18n";
import { FoundationState, FormStatus } from "@stayza/ui";

import {
  hotelClient,
  isSessionFailure,
  returnToSignIn,
} from "../../../features/workspace/api";

function formatDate(value: string): string {
  return new Intl.DateTimeFormat("en-IN", {
    dateStyle: "medium",
    timeStyle: "short",
  }).format(new Date(value));
}

export default function SessionsPage() {
  const [error, setError] = useState<string>();
  const [loading, setLoading] = useState(true);
  const [revoking, setRevoking] = useState<string>();
  const [sessions, setSessions] = useState<SessionView[]>([]);

  const load = useCallback(async () => {
    setError(undefined);
    setLoading(true);
    try {
      const response = await hotelClient.request(
        "sessions_api_v1_auth_sessions_get",
        {},
      );
      setSessions(response.data.sessions);
    } catch (caught) {
      if (isSessionFailure(caught)) returnToSignIn();
      else setError(en.hotelFoundation.states.errorDescription);
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    let active = true;
    void hotelClient
      .request("sessions_api_v1_auth_sessions_get", {})
      .then((response) => {
        if (active) setSessions(response.data.sessions);
      })
      .catch((caught: unknown) => {
        if (isSessionFailure(caught)) returnToSignIn();
        else if (active) setError(en.hotelFoundation.states.errorDescription);
      })
      .finally(() => {
        if (active) setLoading(false);
      });
    return () => {
      active = false;
    };
  }, []);

  async function revoke(sessionId: string, current: boolean) {
    if (revoking !== undefined) return;
    setRevoking(sessionId);
    setError(undefined);
    try {
      await hotelClient.request(
        "revoke_session_api_v1_auth_sessions__session_id__delete",
        { path: { session_id: sessionId } },
      );
      if (current) {
        returnToSignIn("revoked");
        return;
      }
      await load();
    } catch (caught) {
      if (isSessionFailure(caught)) returnToSignIn();
      else setError(en.hotelFoundation.states.errorDescription);
    } finally {
      setRevoking(undefined);
    }
  }

  return (
    <>
      <header className="stayza-page-heading">
        <div>
          <h1>{en.hotelFoundation.sessions.title}</h1>
          <p>{en.hotelFoundation.sessions.description}</p>
        </div>
      </header>
      <FormStatus message={error} tone="error" />
      {loading ? (
        <FoundationState
          description={en.hotelFoundation.states.loadingDescription}
          title={en.hotelFoundation.states.loadingTitle}
          tone="loading"
        />
      ) : sessions.length === 0 ? (
        <FoundationState
          description={en.hotelFoundation.sessions.emptyDescription}
          title={en.hotelFoundation.sessions.emptyTitle}
        />
      ) : (
        <section className="stayza-data-panel" aria-label="Account sessions">
          <ul className="stayza-data-list">
            {sessions.map((session) => (
              <li key={session.id}>
                <div>
                  <h2>
                    {session.current
                      ? en.hotelFoundation.sessions.current
                      : en.hotelFoundation.sessions.other}
                  </h2>
                  <p>
                    Last active {formatDate(session.last_seen_at)} · MFA{" "}
                    {session.mfa_level}
                  </p>
                </div>
                <button
                  className="stayza-secondary-button"
                  disabled={revoking !== undefined}
                  onClick={() => void revoke(session.id, session.current)}
                  type="button"
                >
                  {revoking === session.id
                    ? en.hotelFoundation.sessions.revoking
                    : en.hotelFoundation.sessions.revoke}
                </button>
              </li>
            ))}
          </ul>
        </section>
      )}
    </>
  );
}
