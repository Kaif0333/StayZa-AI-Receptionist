"use client";

import { en } from "@stayza/i18n";
import { FoundationState } from "@stayza/ui";

import { useWorkspace } from "../../../features/workspace/workspace-provider";

export default function OverviewPage() {
  const { organizations, properties, session } = useWorkspace();

  return (
    <>
      <header className="stayza-page-heading">
        <div>
          <h1>{en.hotelFoundation.overview.title}</h1>
          <p>{en.hotelFoundation.overview.description}</p>
        </div>
      </header>
      {organizations.length === 0 ? (
        <FoundationState
          description={en.hotelFoundation.overview.emptyDescription}
          title={en.hotelFoundation.overview.emptyTitle}
          tone="empty"
        />
      ) : (
        <div className="stayza-foundation-grid">
          <section className="stayza-foundation-card">
            <span className="stayza-status-badge stayza-status-badge--success">
              {organizations.length} available
            </span>
            <h2>{en.hotelFoundation.overview.organizationTitle}</h2>
            <p>{en.hotelFoundation.overview.organizationDescription}</p>
          </section>
          <section className="stayza-foundation-card">
            <span className="stayza-status-badge">
              {properties.length} available
            </span>
            <h2>{en.hotelFoundation.overview.propertyTitle}</h2>
            <p>{en.hotelFoundation.overview.propertyDescription}</p>
          </section>
          <section className="stayza-foundation-card">
            <span className="stayza-status-badge stayza-status-badge--success">
              Active · {session.mfa_level} MFA
            </span>
            <h2>{en.hotelFoundation.overview.sessionTitle}</h2>
            <p>{en.hotelFoundation.overview.sessionDescription}</p>
          </section>
        </div>
      )}
    </>
  );
}
