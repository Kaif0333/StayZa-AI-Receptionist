import type { ReactNode } from "react";
import Link from "next/link";
import { ArrowRight, type LucideIcon } from "lucide-react";

import {
  RouteHeroVisual,
  type RouteHeroVisualVariant,
} from "./route-hero-visual";

export interface PageHeroAction {
  href: string;
  label: string;
  variant?: "primary" | "secondary";
}

interface PublicPageProps {
  eyebrow: string;
  title: string;
  description: string;
  actions?: PageHeroAction[];
  aside?: ReactNode;
  children: ReactNode;
  visualVariant: RouteHeroVisualVariant;
}

export function PublicPage({
  eyebrow,
  title,
  description,
  actions = [],
  aside,
  children,
  visualVariant,
}: PublicPageProps) {
  return (
    <>
      <section className="marketing-page-hero">
        <div
          className="marketing-container marketing-page-hero__grid"
          data-has-aside="true"
          data-has-disclosure={Boolean(aside)}
          data-motion="page-hero"
        >
          <div>
            <p className="marketing-eyebrow">{eyebrow}</p>
            <h1>{title}</h1>
            <p className="marketing-page-hero__description">{description}</p>
            {actions.length > 0 ? (
              <div className="marketing-actions">
                {actions.map((action) => (
                  <Link
                    className={
                      action.variant === "secondary"
                        ? "marketing-button marketing-button--secondary"
                        : "marketing-button marketing-button--primary"
                    }
                    data-analytics-event={
                      action.variant === "secondary" ? undefined : "primary_cta"
                    }
                    href={action.href}
                    key={`${action.href}-${action.label}`}
                  >
                    {action.label}
                    <ArrowRight aria-hidden="true" size={17} />
                  </Link>
                ))}
              </div>
            ) : null}
          </div>
          <div className="marketing-page-hero__media">
            <RouteHeroVisual variant={visualVariant} />
            {aside ? (
              <div className="marketing-page-hero__aside">{aside}</div>
            ) : null}
          </div>
        </div>
      </section>
      {children}
    </>
  );
}

interface SectionHeadingProps {
  id?: string;
  eyebrow?: string;
  title: string;
  description?: string;
  align?: "left" | "center";
}

export function SectionHeading({
  id,
  eyebrow,
  title,
  description,
  align = "left",
}: SectionHeadingProps) {
  return (
    <div
      className="marketing-section-heading"
      data-align={align}
      data-motion="heading"
    >
      {eyebrow ? <p className="marketing-eyebrow">{eyebrow}</p> : null}
      <h2 id={id}>{title}</h2>
      {description ? <p>{description}</p> : null}
    </div>
  );
}

interface FeatureCardProps {
  Icon: LucideIcon;
  title: string;
  description: string;
  note?: string;
  visualVariant?: string;
}

export function FeatureCard({
  Icon,
  title,
  description,
  note,
  visualVariant,
}: FeatureCardProps) {
  return (
    <article
      className="marketing-feature-card"
      data-motion="surface"
      data-visual={visualVariant ?? "ambient"}
    >
      <span className="marketing-feature-card__icon">
        <Icon aria-hidden="true" size={24} strokeWidth={1.9} />
      </span>
      <span aria-hidden="true" className="marketing-feature-card__signal">
        {Array.from({ length: 6 }, (_, index) => (
          <i key={index} />
        ))}
      </span>
      <h3>{title}</h3>
      <p>{description}</p>
      {note ? (
        <span className="marketing-feature-card__note">{note}</span>
      ) : null}
    </article>
  );
}

interface DisclosureProps {
  children: ReactNode;
  tone?: "info" | "warm" | "safe";
}

export function Disclosure({ children, tone = "info" }: DisclosureProps) {
  return (
    <div
      className="marketing-disclosure"
      data-motion="note"
      data-tone={tone}
      role="note"
    >
      {children}
    </div>
  );
}

interface CtaBandProps {
  eyebrow?: string;
  title: string;
  description: string;
  primary: PageHeroAction;
  secondary?: PageHeroAction;
}

export function CtaBand({
  eyebrow,
  title,
  description,
  primary,
  secondary,
}: CtaBandProps) {
  return (
    <section className="marketing-cta-band">
      <div
        className="marketing-container marketing-cta-band__inner"
        data-motion="cta"
        data-motion-loop
      >
        <div>
          {eyebrow ? <p className="marketing-eyebrow">{eyebrow}</p> : null}
          <h2>{title}</h2>
          <p>{description}</p>
        </div>
        <div className="marketing-actions">
          <Link
            className="marketing-button marketing-button--on-dark"
            data-analytics-event="primary_cta"
            href={primary.href}
          >
            {primary.label}
            <ArrowRight aria-hidden="true" size={17} />
          </Link>
          {secondary ? (
            <Link
              className="marketing-button marketing-button--ghost-on-dark"
              href={secondary.href}
            >
              {secondary.label}
            </Link>
          ) : null}
        </div>
      </div>
    </section>
  );
}
