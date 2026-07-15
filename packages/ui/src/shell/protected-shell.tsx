import type { ReactNode } from "react";
import {
  Building2,
  CircleUserRound,
  Home,
  KeyRound,
  ShieldCheck,
  UsersRound,
} from "lucide-react";

import { ThemeSelector } from "../theme/theme-selector";

export type ProtectedNavIcon =
  "account" | "overview" | "properties" | "security" | "sessions" | "team";

export interface ProtectedNavItem {
  href: string;
  icon: ProtectedNavIcon;
  label: string;
}

export interface ProtectedShellProps {
  activeHref: string;
  brand: ReactNode;
  children: ReactNode;
  context?: ReactNode;
  navItems: readonly ProtectedNavItem[];
  productName: string;
  sessionSummary?: ReactNode;
  skipLabel: string;
}

const navigationIcons = {
  account: CircleUserRound,
  overview: Home,
  properties: Building2,
  security: ShieldCheck,
  sessions: KeyRound,
  team: UsersRound,
} as const;

export function ProtectedShell({
  activeHref,
  brand,
  children,
  context,
  navItems,
  productName,
  sessionSummary,
  skipLabel,
}: ProtectedShellProps) {
  const mobileItems = navItems.slice(0, 5);
  return (
    <div className="stayza-protected-shell">
      <a className="stayza-skip-link" href="#stayza-protected-content">
        {skipLabel}
      </a>
      <aside className="stayza-protected-sidebar">
        <a
          aria-label={`${productName} home`}
          className="stayza-protected-brand"
          href={navItems[0]?.href ?? "/"}
        >
          <span className="stayza-protected-brand__asset">{brand}</span>
          <span>{productName}</span>
        </a>
        <nav aria-label={`${productName} navigation`}>
          {navItems.map((item) => {
            const Icon = navigationIcons[item.icon];
            const active = activeHref === item.href;
            return (
              <a
                aria-current={active ? "page" : undefined}
                className="stayza-protected-nav-link"
                data-active={active ? "true" : undefined}
                href={item.href}
                key={item.href}
              >
                <Icon aria-hidden="true" size={19} strokeWidth={1.9} />
                <span>{item.label}</span>
              </a>
            );
          })}
        </nav>
        {sessionSummary === undefined ? null : (
          <div className="stayza-protected-sidebar__session">
            {sessionSummary}
          </div>
        )}
      </aside>

      <div className="stayza-protected-workspace">
        <header className="stayza-protected-topbar">
          <div className="stayza-protected-mobile-brand">
            <span className="stayza-protected-brand__asset">{brand}</span>
            <strong>{productName}</strong>
          </div>
          <div className="stayza-protected-context">{context}</div>
          <ThemeSelector />
        </header>
        <main id="stayza-protected-content">{children}</main>
      </div>

      <nav
        aria-label={`${productName} mobile navigation`}
        className="stayza-protected-mobile-nav"
      >
        {mobileItems.map((item) => {
          const Icon = navigationIcons[item.icon];
          const active = activeHref === item.href;
          return (
            <a
              aria-current={active ? "page" : undefined}
              data-active={active ? "true" : undefined}
              href={item.href}
              key={item.href}
            >
              <Icon aria-hidden="true" size={20} strokeWidth={1.9} />
              <span>{item.label}</span>
            </a>
          );
        })}
      </nav>
    </div>
  );
}
