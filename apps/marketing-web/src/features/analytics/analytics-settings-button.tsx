"use client";

import { SlidersHorizontal } from "lucide-react";

import { openPublicAnalyticsSettings } from "./analytics-events";

export function AnalyticsSettingsButton({ enabled }: { enabled: boolean }) {
  if (!enabled) {
    return null;
  }
  return (
    <button
      className="marketing-footer__privacy-button"
      onClick={openPublicAnalyticsSettings}
      type="button"
    >
      <SlidersHorizontal aria-hidden="true" size={14} />
      Analytics choices
    </button>
  );
}
