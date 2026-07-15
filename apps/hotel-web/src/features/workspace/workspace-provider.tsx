"use client";

import Image from "next/image";
import { usePathname } from "next/navigation";
import {
  createContext,
  useCallback,
  useContext,
  useEffect,
  useMemo,
  useState,
  type ReactNode,
} from "react";

import type {
  OrganizationView,
  PropertyView,
  SessionView,
} from "@stayza/api-client";
import { appIcon } from "@stayza/brand";
import { en } from "@stayza/i18n";
import {
  FoundationState,
  ProtectedShell,
  type ProtectedNavItem,
} from "@stayza/ui";

import { hotelClient, isSessionFailure, returnToSignIn } from "./api";

interface WorkspaceContextValue {
  organizations: OrganizationView[];
  properties: PropertyView[];
  reload: () => Promise<void>;
  selectedOrganizationId: string;
  selectedPropertyId: string;
  session: SessionView;
  setSelectedOrganizationId: (organizationId: string) => void;
  setSelectedPropertyId: (propertyId: string) => void;
}

const WorkspaceContext = createContext<WorkspaceContextValue | null>(null);

async function fetchWorkspaceFoundation() {
  const [sessionResponse, organizationResponse] = await Promise.all([
    hotelClient.request("current_session_api_v1_auth_session_get", {}),
    hotelClient.request("organizations_api_v1_organizations_get", {
      query: {},
    }),
  ]);
  return {
    organizations: organizationResponse.data.items,
    session: sessionResponse.data,
  };
}

const navItems: readonly ProtectedNavItem[] = [
  {
    href: "/overview",
    icon: "overview",
    label: en.hotelFoundation.navigation.overview,
  },
  {
    href: "/account",
    icon: "account",
    label: en.hotelFoundation.navigation.account,
  },
  {
    href: "/sessions",
    icon: "sessions",
    label: en.hotelFoundation.navigation.sessions,
  },
  {
    href: "/properties",
    icon: "properties",
    label: en.hotelFoundation.navigation.properties,
  },
  {
    href: "/team",
    icon: "team",
    label: en.hotelFoundation.navigation.team,
  },
];

export function useWorkspace(): WorkspaceContextValue {
  const value = useContext(WorkspaceContext);
  if (value === null) {
    throw new Error("useWorkspace must be used inside WorkspaceProvider");
  }
  return value;
}

export function WorkspaceProvider({ children }: { children: ReactNode }) {
  const pathname = usePathname();
  const [error, setError] = useState(false);
  const [loading, setLoading] = useState(true);
  const [organizations, setOrganizations] = useState<OrganizationView[]>([]);
  const [properties, setProperties] = useState<PropertyView[]>([]);
  const [propertiesOrganizationId, setPropertiesOrganizationId] = useState("");
  const [selectedOrganizationId, selectOrganization] = useState("");
  const [selectedPropertyId, selectProperty] = useState("");
  const [session, setSession] = useState<SessionView>();

  const load = useCallback(async () => {
    setError(false);
    setLoading(true);
    try {
      const response = await fetchWorkspaceFoundation();
      setSession(response.session);
      setOrganizations(response.organizations);
      selectOrganization((current) =>
        response.organizations.some((item) => item.id === current)
          ? current
          : (response.organizations[0]?.id ?? ""),
      );
    } catch (caught) {
      if (isSessionFailure(caught)) {
        returnToSignIn();
        return;
      }
      setError(true);
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    let active = true;
    void fetchWorkspaceFoundation()
      .then((response) => {
        if (!active) return;
        setSession(response.session);
        setOrganizations(response.organizations);
        selectOrganization(response.organizations[0]?.id ?? "");
      })
      .catch((caught: unknown) => {
        if (isSessionFailure(caught)) returnToSignIn();
        else if (active) setError(true);
      })
      .finally(() => {
        if (active) setLoading(false);
      });
    return () => {
      active = false;
    };
  }, []);

  useEffect(() => {
    if (selectedOrganizationId === "") return;
    let active = true;
    void hotelClient
      .request(
        "properties_api_v1_organizations__organization_id__properties_get",
        {
          path: { organization_id: selectedOrganizationId },
          query: {},
        },
      )
      .then((response) => {
        if (!active) return;
        setProperties(response.data.items);
        setPropertiesOrganizationId(selectedOrganizationId);
        selectProperty((current) =>
          response.data.items.some((item) => item.id === current)
            ? current
            : "",
        );
      })
      .catch((caught: unknown) => {
        if (isSessionFailure(caught)) returnToSignIn();
        else if (active) setError(true);
      });
    return () => {
      active = false;
    };
  }, [selectedOrganizationId]);

  const currentProperties = useMemo(
    () =>
      propertiesOrganizationId === selectedOrganizationId ? properties : [],
    [properties, propertiesOrganizationId, selectedOrganizationId],
  );

  const contextValue = useMemo<WorkspaceContextValue | null>(
    () =>
      session === undefined
        ? null
        : {
            organizations,
            properties: currentProperties,
            reload: load,
            selectedOrganizationId,
            selectedPropertyId,
            session,
            setSelectedOrganizationId: (organizationId) => {
              selectOrganization(organizationId);
              selectProperty("");
            },
            setSelectedPropertyId: selectProperty,
          },
    [
      load,
      organizations,
      currentProperties,
      selectedOrganizationId,
      selectedPropertyId,
      session,
    ],
  );

  if (loading) {
    return (
      <main className="stayza-standalone-state">
        <FoundationState
          description={en.hotelFoundation.states.loadingDescription}
          title={en.hotelFoundation.states.loadingTitle}
          tone="loading"
        />
      </main>
    );
  }

  if (error || session === undefined || contextValue === null) {
    return (
      <main className="stayza-standalone-state">
        <FoundationState
          action={
            <button
              className="stayza-secondary-button"
              onClick={() => void load()}
              type="button"
            >
              {en.hotelFoundation.states.retry}
            </button>
          }
          description={en.hotelFoundation.states.errorDescription}
          title={en.hotelFoundation.states.errorTitle}
          tone="error"
        />
      </main>
    );
  }

  return (
    <WorkspaceContext.Provider value={contextValue}>
      <ProtectedShell
        activeHref={pathname}
        brand={<Image alt="" src={appIcon} priority />}
        context={
          <HotelContextSelector
            organizations={organizations}
            properties={currentProperties}
            selectedOrganizationId={selectedOrganizationId}
            selectedPropertyId={selectedPropertyId}
            setSelectedOrganizationId={contextValue.setSelectedOrganizationId}
            setSelectedPropertyId={selectProperty}
          />
        }
        navItems={navItems}
        productName={en.hotelFoundation.productName}
        sessionSummary={
          <p>
            Protected app session
            <br />
            MFA: {session.mfa_level}
          </p>
        }
        skipLabel={en.hotelFoundation.skip}
      >
        {children}
      </ProtectedShell>
    </WorkspaceContext.Provider>
  );
}

interface HotelContextSelectorProps {
  organizations: OrganizationView[];
  properties: PropertyView[];
  selectedOrganizationId: string;
  selectedPropertyId: string;
  setSelectedOrganizationId: (organizationId: string) => void;
  setSelectedPropertyId: (propertyId: string) => void;
}

function HotelContextSelector({
  organizations,
  properties,
  selectedOrganizationId,
  selectedPropertyId,
  setSelectedOrganizationId,
  setSelectedPropertyId,
}: HotelContextSelectorProps) {
  return (
    <>
      <div className="stayza-context-group">
        <label htmlFor="organization-context">
          {en.hotelFoundation.context.organization}
        </label>
        <select
          className="stayza-context-select"
          disabled={organizations.length === 0}
          id="organization-context"
          onChange={(event) => setSelectedOrganizationId(event.target.value)}
          value={selectedOrganizationId}
        >
          {organizations.map((organization) => (
            <option key={organization.id} value={organization.id}>
              {organization.display_name}
            </option>
          ))}
        </select>
      </div>
      <div className="stayza-context-group">
        <label htmlFor="property-context">
          {en.hotelFoundation.context.property}
        </label>
        <select
          className="stayza-context-select"
          disabled={selectedOrganizationId === ""}
          id="property-context"
          onChange={(event) => setSelectedPropertyId(event.target.value)}
          value={selectedPropertyId}
        >
          <option value="">{en.hotelFoundation.context.allProperties}</option>
          {properties.map((property) => (
            <option key={property.id} value={property.id}>
              {property.name}
            </option>
          ))}
        </select>
      </div>
    </>
  );
}
