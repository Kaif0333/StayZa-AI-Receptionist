import { createStayZaClient, StayZaApiError } from "@stayza/api-client";

export const hotelClient = createStayZaClient({
  baseUrl: process.env.NEXT_PUBLIC_STAYZA_API_URL ?? "http://localhost:8000",
});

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
