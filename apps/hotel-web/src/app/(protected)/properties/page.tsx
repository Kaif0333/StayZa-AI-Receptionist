"use client";

import { en } from "@stayza/i18n";
import { FoundationState } from "@stayza/ui";

import { useWorkspace } from "../../../features/workspace/workspace-provider";

export default function PropertiesPage() {
  const { organizations, properties, selectedOrganizationId } = useWorkspace();
  const organization = organizations.find(
    (item) => item.id === selectedOrganizationId,
  );

  return (
    <>
      <header className="stayza-page-heading">
        <div>
          <h1>{en.hotelFoundation.properties.title}</h1>
          <p>{en.hotelFoundation.properties.description}</p>
        </div>
      </header>
      {properties.length === 0 ? (
        <FoundationState
          description={en.hotelFoundation.properties.emptyDescription}
          title={en.hotelFoundation.properties.emptyTitle}
        />
      ) : (
        <section
          className="stayza-data-panel"
          aria-label="Organization properties"
        >
          <ul className="stayza-data-list">
            {properties.map((property) => (
              <li key={property.id}>
                <div>
                  <h2>{property.name}</h2>
                  <p>
                    {organization?.display_name} · {property.timezone} ·{" "}
                    {property.currency}
                  </p>
                </div>
                <span
                  className={`stayza-status-badge${
                    property.status === "active"
                      ? " stayza-status-badge--success"
                      : ""
                  }`}
                >
                  {property.status}
                </span>
              </li>
            ))}
          </ul>
        </section>
      )}
    </>
  );
}
