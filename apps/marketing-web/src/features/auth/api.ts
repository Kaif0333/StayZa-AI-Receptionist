import { createStayZaClient, StayZaApiError } from "@stayza/api-client";

const apiBaseUrl =
  process.env.NEXT_PUBLIC_STAYZA_API_URL ?? "http://localhost:8000";

export const authClient = createStayZaClient({ baseUrl: apiBaseUrl });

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
  const hotelOrigin =
    process.env.NEXT_PUBLIC_STAYZA_HOTEL_URL ?? "http://localhost:3001";
  if (returnTo === null) return `${hotelOrigin}/overview`;

  try {
    const destination = new URL(returnTo, hotelOrigin);
    if (destination.origin !== new URL(hotelOrigin).origin) {
      return `${hotelOrigin}/overview`;
    }
    return destination.toString();
  } catch {
    return `${hotelOrigin}/overview`;
  }
}
