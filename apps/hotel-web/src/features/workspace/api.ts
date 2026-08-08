import {
  createStayZaClient,
  resolveStayZaApiBaseUrl,
  StayZaApiError,
  type StayZaApiRuntimeEnvironment,
} from "@stayza/api-client";

const UNAVAILABLE_API_ORIGIN =
  "https://stayza-hotel-api-configuration-unavailable.invalid";

export function getHotelApiBaseUrl(
  environment: StayZaApiRuntimeEnvironment = process.env,
): string {
  return resolveStayZaApiBaseUrl(environment);
}

function configuredHotelClient() {
  try {
    return createStayZaClient({
      automaticSessionRefresh: true,
      baseUrl: getHotelApiBaseUrl({
        NODE_ENV: process.env.NODE_ENV,
        NEXT_PUBLIC_STAYZA_API_URL: process.env.NEXT_PUBLIC_STAYZA_API_URL,
      }),
      sessionAudience: "app",
    });
  } catch (error) {
    const failure =
      error instanceof Error
        ? error
        : new Error("StayZa hotel API configuration is unavailable.");
    return createStayZaClient({
      automaticSessionRefresh: false,
      baseUrl: UNAVAILABLE_API_ORIGIN,
      fetchImplementation: () => Promise.reject(failure),
      sessionAudience: "app",
    });
  }
}

export const hotelClient = configuredHotelClient();

export function isSessionFailure(error: unknown): boolean {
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

export function returnToSignIn(reason = "expired"): void {
  const marketingOrigin =
    process.env.NEXT_PUBLIC_STAYZA_MARKETING_URL ?? "http://localhost:3000";
  const login = new URL("/login", marketingOrigin);
  login.searchParams.set("reason", reason);
  login.searchParams.set("returnTo", window.location.href);
  window.location.replace(login.toString());
}
