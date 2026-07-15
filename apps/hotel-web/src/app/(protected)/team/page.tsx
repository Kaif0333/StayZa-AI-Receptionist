"use client";

import { useEffect, useState } from "react";

import type { MembershipView } from "@stayza/api-client";
import { StayZaApiError } from "@stayza/api-client";
import { en } from "@stayza/i18n";
import { FoundationState, PermissionState } from "@stayza/ui";

import {
  hotelClient,
  isSessionFailure,
  returnToSignIn,
} from "../../../features/workspace/api";
import { useWorkspace } from "../../../features/workspace/workspace-provider";

function readableRole(role: string): string {
  return role
    .toLowerCase()
    .split("_")
    .map((word) => `${word[0]?.toUpperCase()}${word.slice(1)}`)
    .join(" ");
}

export default function TeamPage() {
  const { selectedOrganizationId } = useWorkspace();
  const [result, setResult] = useState<{
    error: boolean;
    memberships: MembershipView[];
    organizationId: string;
    permissionDenied: boolean;
  }>({
    error: false,
    memberships: [],
    organizationId: "",
    permissionDenied: false,
  });

  useEffect(() => {
    if (selectedOrganizationId === "") return;
    let active = true;
    void hotelClient
      .request(
        "memberships_api_v1_organizations__organization_id__memberships_get",
        {
          path: { organization_id: selectedOrganizationId },
          query: {},
        },
      )
      .then((response) => {
        if (active) {
          setResult({
            error: false,
            memberships: response.data.items,
            organizationId: selectedOrganizationId,
            permissionDenied: false,
          });
        }
      })
      .catch((caught: unknown) => {
        if (isSessionFailure(caught)) returnToSignIn();
        else if (
          active &&
          caught instanceof StayZaApiError &&
          caught.code === "PERMISSION_DENIED"
        ) {
          setResult({
            error: false,
            memberships: [],
            organizationId: selectedOrganizationId,
            permissionDenied: true,
          });
        } else if (active) {
          setResult({
            error: true,
            memberships: [],
            organizationId: selectedOrganizationId,
            permissionDenied: false,
          });
        }
      });
    return () => {
      active = false;
    };
  }, [selectedOrganizationId]);

  const loading =
    selectedOrganizationId !== "" &&
    result.organizationId !== selectedOrganizationId;
  const memberships =
    result.organizationId === selectedOrganizationId ? result.memberships : [];
  const permissionDenied =
    result.organizationId === selectedOrganizationId && result.permissionDenied;
  const error =
    result.organizationId === selectedOrganizationId && result.error;

  return (
    <>
      <header className="stayza-page-heading">
        <div>
          <h1>{en.hotelFoundation.team.title}</h1>
          <p>{en.hotelFoundation.team.description}</p>
        </div>
      </header>
      {loading ? (
        <FoundationState
          description={en.hotelFoundation.states.loadingDescription}
          title={en.hotelFoundation.states.loadingTitle}
          tone="loading"
        />
      ) : error ? (
        <FoundationState
          action={<a href="/team">Try again</a>}
          description={en.hotelFoundation.states.errorDescription}
          title={en.hotelFoundation.states.errorTitle}
          tone="error"
        />
      ) : permissionDenied ? (
        <PermissionState
          action={<a href="/account">Review account access</a>}
          description={en.hotelFoundation.team.permissionDescription}
          title={en.hotelFoundation.team.permissionTitle}
        />
      ) : memberships.length === 0 ? (
        <FoundationState
          description={en.hotelFoundation.team.emptyDescription}
          title={en.hotelFoundation.team.emptyTitle}
        />
      ) : (
        <section className="stayza-data-panel" aria-label="Team memberships">
          <ul className="stayza-data-list">
            {memberships.map((membership, index) => (
              <li key={membership.id}>
                <div>
                  <h2>Team member {index + 1}</h2>
                  <p>
                    {membership.roles.length === 0
                      ? "No active role"
                      : membership.roles
                          .map((role) => readableRole(role.role_code))
                          .join(", ")}
                  </p>
                </div>
                <span className="stayza-status-badge">{membership.status}</span>
              </li>
            ))}
          </ul>
        </section>
      )}
    </>
  );
}
