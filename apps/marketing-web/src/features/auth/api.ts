import { createStayZaClient, StayZaApiError } from "@stayza/api-client";

const LOCAL_API_BASE_URL = "http://localhost:8000";
const LOCAL_HOTEL_ORIGIN = "http://localhost:3001";
const UNAVAILABLE_AUTH_ORIGIN =
  "https://stayza-auth-configuration-unavailable.invalid";

export interface AuthRuntimeEnvironment {
  readonly NODE_ENV?: string;
  readonly NEXT_PUBLIC_STAYZA_API_URL?: string;
  readonly NEXT_PUBLIC_STAYZA_HOTEL_URL?: string;
}

export interface AuthRuntimeConfig {
  readonly apiBaseUrl: string;
  readonly hotelOrigin: string;
}

function isDevelopmentOrTest(environment: AuthRuntimeEnvironment): boolean {
  const nodeEnvironment = environment.NODE_ENV?.trim().toLowerCase();
  return nodeEnvironment === "development" || nodeEnvironment === "test";
}

function isLoopbackHostname(hostname: string): boolean {
  const normalizedHostname = hostname.toLowerCase();
  return (
    normalizedHostname === "localhost" ||
    normalizedHostname.endsWith(".localhost") ||
    normalizedHostname === "[::1]" ||
    normalizedHostname === "::1" ||
    normalizedHostname === "0.0.0.0" ||
    normalizedHostname.startsWith("127.")
  );
}

function configurationError(
  variableName: "NEXT_PUBLIC_STAYZA_API_URL" | "NEXT_PUBLIC_STAYZA_HOTEL_URL",
  localRuntime: boolean,
): Error {
  const requirement = localRuntime
    ? "an absolute HTTPS origin or an HTTP loopback origin"
    : "an absolute, non-loopback HTTPS origin";

  return new Error(
    `StayZa authentication is unavailable: ${variableName} must be ${requirement} without credentials, a path, query parameters, or a fragment.`,
  );
}

function resolveAuthOrigin(
  variableName: "NEXT_PUBLIC_STAYZA_API_URL" | "NEXT_PUBLIC_STAYZA_HOTEL_URL",
  configuredValue: string | undefined,
  localDefault: string,
  localRuntime: boolean,
): string {
  const candidate =
    configuredValue?.trim() || (localRuntime ? localDefault : "");
  if (!candidate || /[\r\n]/u.test(candidate)) {
    throw configurationError(variableName, localRuntime);
  }

  let url: URL;
  try {
    url = new URL(candidate);
  } catch {
    throw configurationError(variableName, localRuntime);
  }

  const loopback = isLoopbackHostname(url.hostname);
  const permittedProtocol = localRuntime
    ? url.protocol === "https:" || (url.protocol === "http:" && loopback)
    : url.protocol === "https:" && !loopback;
  const isRootOrigin =
    url.pathname === "/" && url.search === "" && url.hash === "";

  if (
    !permittedProtocol ||
    url.username !== "" ||
    url.password !== "" ||
    !isRootOrigin
  ) {
    throw configurationError(variableName, localRuntime);
  }

  return url.origin;
}

export function getAuthRuntimeConfig(
  environment: AuthRuntimeEnvironment = process.env,
): AuthRuntimeConfig {
  const localRuntime = isDevelopmentOrTest(environment);

  return {
    apiBaseUrl: resolveAuthOrigin(
      "NEXT_PUBLIC_STAYZA_API_URL",
      environment.NEXT_PUBLIC_STAYZA_API_URL,
      LOCAL_API_BASE_URL,
      localRuntime,
    ),
    hotelOrigin: resolveAuthOrigin(
      "NEXT_PUBLIC_STAYZA_HOTEL_URL",
      environment.NEXT_PUBLIC_STAYZA_HOTEL_URL,
      LOCAL_HOTEL_ORIGIN,
      localRuntime,
    ),
  };
}

function readAuthRuntimeState():
  | { config: AuthRuntimeConfig; failure: null }
  | { config: null; failure: Error } {
  try {
    return {
      config: getAuthRuntimeConfig({
        NODE_ENV: process.env.NODE_ENV,
        NEXT_PUBLIC_STAYZA_API_URL: process.env.NEXT_PUBLIC_STAYZA_API_URL,
        NEXT_PUBLIC_STAYZA_HOTEL_URL: process.env.NEXT_PUBLIC_STAYZA_HOTEL_URL,
      }),
      failure: null,
    };
  } catch (error) {
    return {
      config: null,
      failure:
        error instanceof Error
          ? error
          : new Error("StayZa authentication configuration is unavailable."),
    };
  }
}

function createUnavailableAuthClient(failure: Error) {
  const rejectRequest: typeof fetch = () => Promise.reject(failure);
  return createStayZaClient({
    baseUrl: UNAVAILABLE_AUTH_ORIGIN,
    fetchImplementation: rejectRequest,
  });
}

const authRuntimeState = readAuthRuntimeState();

export const authClient =
  authRuntimeState.config === null
    ? createUnavailableAuthClient(authRuntimeState.failure)
    : createStayZaClient({ baseUrl: authRuntimeState.config.apiBaseUrl });

export interface AuthFailure {
  fieldErrors: Record<string, string>;
  messages: string[];
  supportReference?: string;
}

export function describeAuthFailure(error: unknown): AuthFailure {
  if (!(error instanceof StayZaApiError)) {
    return {
      fieldErrors: {},
      messages: [
        "The account service is temporarily unavailable. Your details were not submitted. Keep this page open and try again.",
      ],
    };
  }

  const fieldErrors = Object.fromEntries(
    error.fieldErrors.map((item) => [
      item.field.split(".").at(-1) ?? item.field,
      item.message,
    ]),
  );
  return {
    fieldErrors,
    messages: [
      error.message,
      ...(error.supportReference
        ? [`Support reference: ${error.supportReference}`]
        : []),
    ],
    supportReference: error.supportReference || undefined,
  };
}

export function hotelDestination(returnTo: string | null): string {
  if (authRuntimeState.config === null) {
    throw authRuntimeState.failure;
  }

  const hotelOrigin = authRuntimeState.config.hotelOrigin;
  if (returnTo === null) return `${hotelOrigin}/overview`;

  try {
    const destination = new URL(returnTo, hotelOrigin);
    if (
      destination.origin !== hotelOrigin ||
      destination.username !== "" ||
      destination.password !== ""
    ) {
      return `${hotelOrigin}/overview`;
    }
    return destination.toString();
  } catch {
    return `${hotelOrigin}/overview`;
  }
}
