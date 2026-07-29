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
    <footer aria-label="StayZa footer" className="marketing-footer">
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
            Careful AI front-desk software for modern Indian hospitality—clear
            communication, verified systems, and hotel teams in control.
          </p>
          <Link
            className="marketing-footer__demo-link"
            href="/demo"
            prefetch={false}
          >
            Explore synthetic demo
            <ArrowUpRight aria-hidden="true" size={16} />
          </Link>
        </div>

        {footerNavigation.map((group, groupIndex) => {
          const headingId = `marketing-footer-group-${groupIndex}`;
          return (
            <nav
              aria-labelledby={headingId}
              className="marketing-footer__nav"
              data-motion="surface"
              key={group.label}
            >
              <h2 id={headingId}>{group.label}</h2>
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
          );
        })}
      </div>
      <div className="marketing-container marketing-footer__bottom">
        <p>© 2026 StayZa. Product preview in active development.</p>
        <div className="marketing-footer__disclosure">
          <p>
            This preview is not connected to a live provider or production
            hotel.
          </p>
          <AnalyticsSettingsButton enabled={analyticsEnabled} />
        </div>
      </div>
    </footer>
  );
}
