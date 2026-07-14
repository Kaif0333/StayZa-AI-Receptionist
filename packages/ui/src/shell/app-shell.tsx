import type { ReactNode } from "react";

import { ThemeSelector } from "../theme/theme-selector";

export interface AppShellProps {
  productName: "StayZa Marketing" | "StayZa Hotel" | "StayZa Admin";
  eyebrow: string;
  title: string;
  description: string;
  children?: ReactNode;
}

export function AppShell({
  productName,
  eyebrow,
  title,
  description,
  children,
}: AppShellProps) {
  return (
    <div className="stayza-shell">
      <header className="stayza-header">
        <a
          aria-label={`${productName} home`}
          className="stayza-product"
          href="/"
        >
          <span aria-hidden="true" className="stayza-product-mark">
            S
          </span>
          <span>{productName}</span>
        </a>
        <ThemeSelector />
      </header>
      <main className="stayza-main">
        <section aria-labelledby="stayza-shell-title" className="stayza-hero">
          <div>
            <p className="stayza-eyebrow">{eyebrow}</p>
            <h1 id="stayza-shell-title">{title}</h1>
            <p className="stayza-description">{description}</p>
          </div>
          <span className="stayza-synthetic-badge">Synthetic demo data</span>
        </section>
        {children}
      </main>
    </div>
  );
}
