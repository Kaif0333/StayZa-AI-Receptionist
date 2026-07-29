import type { ReactNode } from "react";

import { getPublicAnalyticsConfig } from "../../features/analytics/analytics-config";
import { PublicAnalytics } from "../../features/analytics/public-analytics";
import { PublicFooter } from "./footer";
import { PublicHeader } from "./header";
import { MarketingMotionController } from "./motion-controller";

export function PublicSiteLayout({ children }: { children: ReactNode }) {
  const analyticsConfig = getPublicAnalyticsConfig();
  return (
    <div className="marketing-site">
      <div aria-hidden="true" className="marketing-scroll-progress" />
      <MarketingMotionController />
      <PublicHeader />
      <main id="main-content" tabIndex={-1}>
        {children}
      </main>
      <PublicFooter analyticsEnabled={analyticsConfig.enabled} />
      <PublicAnalytics config={analyticsConfig} />
    </div>
  );
}
