import { createStayZaClient, StayZaApiError } from "@stayza/api-client";

export const adminClient = createStayZaClient({
  baseUrl: process.env.NEXT_PUBLIC_STAYZA_API_URL ?? "http://localhost:8000",
});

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
