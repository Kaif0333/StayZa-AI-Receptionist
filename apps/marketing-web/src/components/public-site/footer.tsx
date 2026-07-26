import Image from "next/image";
import Link from "next/link";
import { ArrowUpRight } from "lucide-react";
import { appIcon } from "@stayza/brand";

import { footerNavigation } from "../../content/site-content";
import { AnalyticsSettingsButton } from "../../features/analytics/analytics-settings-button";

export function PublicFooter({
  analyticsEnabled = false,
}: {
  analyticsEnabled?: boolean;
}) {
  return (
    <footer className="marketing-footer">
      <div
        className="marketing-container marketing-footer__grid"
        data-motion="footer"
      >
        <div className="marketing-footer__brand" data-motion="slide-inline">
          <Link className="marketing-brand" href="/" aria-label="StayZa home">
            <Image
              alt=""
              className="marketing-brand__icon"
              height={42}
              src={appIcon}
              width={42}
            />
            <span className="marketing-brand__wordmark">StayZa</span>
          </Link>
          <p>
            A careful AI front-desk platform for modern Indian hospitality,
            designed to communicate clearly while verified systems and hotel
            teams remain in control.
          </p>
          <Link
            className="marketing-footer__demo-link"
            href="/demo"
            prefetch={false}
          >
            Explore the synthetic demo
            <ArrowUpRight aria-hidden="true" size={16} />
          </Link>
        </div>

        {footerNavigation.map((group) => (
          <nav aria-label={group.label} data-motion="surface" key={group.label}>
            <h2>{group.label}</h2>
            <ul>
              {group.items.map((item) => (
                <li key={item.href}>
                  <Link href={item.href} prefetch={false}>
                    {item.label}
                  </Link>
                </li>
              ))}
            </ul>
          </nav>
        ))}
      </div>
      <div className="marketing-container marketing-footer__bottom">
        <p>© 2026 StayZa. Product development in progress.</p>
        <div>
          <p>
            No live provider or production-hotel claim is made by this preview.
          </p>
          <AnalyticsSettingsButton enabled={analyticsEnabled} />
        </div>
      </div>
    </footer>
  );
}
