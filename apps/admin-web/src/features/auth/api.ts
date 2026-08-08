import {
  createStayZaClient,
  resolveStayZaApiBaseUrl,
  StayZaApiError,
  type StayZaApiRuntimeEnvironment,
} from "@stayza/api-client";

const UNAVAILABLE_API_ORIGIN =
  "https://stayza-admin-api-configuration-unavailable.invalid";

export function getAdminApiBaseUrl(
  environment: StayZaApiRuntimeEnvironment = process.env,
): string {
  return resolveStayZaApiBaseUrl(environment);
}

function configuredAdminClient() {
  try {
    return createStayZaClient({
      automaticSessionRefresh: false,
      baseUrl: getAdminApiBaseUrl({
        NODE_ENV: process.env.NODE_ENV,
        NEXT_PUBLIC_STAYZA_API_URL: process.env.NEXT_PUBLIC_STAYZA_API_URL,
      }),
      sessionAudience: "admin",
    });
  } catch (error) {
    const failure =
      error instanceof Error
        ? error
        : new Error("StayZa admin API configuration is unavailable.");
    return createStayZaClient({
      automaticSessionRefresh: false,
      baseUrl: UNAVAILABLE_API_ORIGIN,
      fetchImplementation: () => Promise.reject(failure),
      sessionAudience: "admin",
    });
  }
}

export const adminClient = configuredAdminClient();

export function adminErrorMessage(error: unknown): string {
  if (error instanceof StayZaApiError) {
    return error.supportReference
      ? `${error.message} Support reference: ${error.supportReference}`
      : error.message;
  }
  return "StayZa Admin could not be reached. Check your connection and try again.";
}

export function isAdminSessionFailure(error: unknown): boolean {
  return (
    error instanceof StayZaApiError &&
    [
      "AUTHENTICATION_REQUIRED",
      "AUTH_SESSION_EXPIRED",
      "AUTH_SESSION_REVOKED",
      "AUTH_REFRESH_REUSE_DETECTED",
    ].includes(error.code)
  );
}
