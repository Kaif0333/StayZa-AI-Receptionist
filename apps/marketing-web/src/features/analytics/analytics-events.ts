export type PublicAnalyticsEventName =
  "lead_form_started" | "lead_form_submitted" | "page_view" | "primary_cta";

export const PUBLIC_ANALYTICS_EVENT = "stayza:public-analytics";
export const PUBLIC_ANALYTICS_SETTINGS_EVENT =
  "stayza:public-analytics-settings";

export function dispatchPublicAnalyticsEvent(
  eventName: Exclude<PublicAnalyticsEventName, "page_view">,
) {
  if (typeof window === "undefined") {
    return;
  }
  window.dispatchEvent(
    new CustomEvent(PUBLIC_ANALYTICS_EVENT, {
      detail: { eventName },
    }),
  );
}

export function openPublicAnalyticsSettings() {
  if (typeof window === "undefined") {
    return;
  }
  window.dispatchEvent(new Event(PUBLIC_ANALYTICS_SETTINGS_EVENT));
}
