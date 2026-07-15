import type { ReactNode } from "react";
import { Headphones, ShieldCheck, Sparkles } from "lucide-react";

import { ThemeSelector } from "../theme/theme-selector";

export interface AuthLayoutProps {
  brand: ReactNode;
  children: ReactNode;
  description: string;
  eyebrow: string;
  footer?: ReactNode;
  productName: string;
  reassurance: readonly [string, string, string];
  supportDescription: string;
  supportTitle: string;
  title: string;
}

export function AuthLayout({
  brand,
  children,
  description,
  eyebrow,
  footer,
  productName,
  reassurance,
  supportDescription,
  supportTitle,
  title,
}: AuthLayoutProps) {
  const icons = [ShieldCheck, Sparkles, Headphones] as const;

  return (
    <div className="stayza-auth-page">
      <header className="stayza-auth-header">
        <a
          aria-label={`${productName} home`}
          className="stayza-auth-brand"
          href="/"
        >
          <span className="stayza-auth-brand__asset">{brand}</span>
          <span>{productName}</span>
        </a>
        <ThemeSelector />
      </header>

      <main className="stayza-auth-main">
        <aside className="stayza-auth-story" aria-labelledby="auth-story-title">
          <p className="stayza-auth-eyebrow">{eyebrow}</p>
          <h2 id="auth-story-title">{supportTitle}</h2>
          <p>{supportDescription}</p>
          <ul aria-label="StayZa account safeguards">
            {reassurance.map((item, index) => {
              const Icon = icons[index];
              return (
                <li key={item}>
                  <Icon aria-hidden="true" size={20} strokeWidth={1.9} />
                  <span>{item}</span>
                </li>
              );
            })}
          </ul>
        </aside>

        <section className="stayza-auth-card" aria-labelledby="auth-page-title">
          <div className="stayza-auth-card__heading">
            <p className="stayza-auth-eyebrow">{eyebrow}</p>
            <h1 id="auth-page-title">{title}</h1>
            <p>{description}</p>
          </div>
          {children}
          {footer === undefined ? null : (
            <div className="stayza-auth-card__footer">{footer}</div>
          )}
        </section>
      </main>
    </div>
  );
}
