import type { ReactNode } from "react";
import { getImageProps } from "next/image";
import Link from "next/link";
import { ArrowRight, CheckCircle2, type LucideIcon } from "lucide-react";

import {
  RouteHeroVisual,
  type RouteHeroVisualVariant,
} from "./route-hero-visual";
import { KineticHeading } from "./kinetic-heading";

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
          data-pointer-field
          data-spatial-stage="route-hero"
        >
          <div>
            <p className="marketing-eyebrow">{eyebrow}</p>
            <KineticHeading lines={[{ text: title }]} />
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
                    data-magnetic={
                      action.variant === "secondary" ? undefined : true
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
          <div
            className="marketing-page-hero__media"
            data-spatial-scroll="route-hero"
          >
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
  href?: string;
  visualVariant?: string;
}

export function FeatureCard({
  Icon,
  title,
  description,
  note,
  href,
  visualVariant,
}: FeatureCardProps) {
  const content = (
    <>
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
    </>
  );

  if (href) {
    return (
      <Link
        className="marketing-feature-card marketing-feature-card--link"
        data-motion="surface"
        data-pointer-field
        data-visual={visualVariant ?? "ambient"}
        href={href}
      >
        {content}
      </Link>
    );
  }

  return (
    <article
      className="marketing-feature-card"
      data-motion="surface"
      data-pointer-field
      data-visual={visualVariant ?? "ambient"}
    >
      {content}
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

interface EditorialStoryProps {
  eyebrow: string;
  title: string;
  description: string;
  imageSrc: string;
  imageAlt: string;
  imageHeight?: number;
  imagePosition?: string;
  imageWidth?: number;
  imageKind?: "photo" | "product";
  mobileImageHeight?: number;
  mobileImagePosition?: string;
  mobileImageSrc?: string;
  mobileImageWidth?: number;
  caption: string;
  points: readonly string[];
  layout?: "split" | "wide";
  mediaSide?: "start" | "end";
  action?: PageHeroAction;
  tone?: "primary" | "safe" | "warm" | "info";
}

export function EditorialStory({
  eyebrow,
  title,
  description,
  imageSrc,
  imageAlt,
  imageHeight = 960,
  imagePosition = "center",
  imageWidth = 1536,
  imageKind = "photo",
  mobileImageHeight = 1200,
  mobileImagePosition = "center",
  mobileImageSrc,
  mobileImageWidth = 1600,
  caption,
  points,
  layout = "split",
  mediaSide = "start",
  action,
  tone = "primary",
}: EditorialStoryProps) {
  const desktopSizes =
    layout === "wide"
      ? "(max-width: 736px) calc(125vw - 1.5625rem), (max-width: 1216px) calc(100vw - 2rem), 1216px"
      : "(max-width: 736px) calc(125vw - 1.5625rem), (max-width: 992px) calc(100vw - 2rem), 1200px";
  const { props: desktopImageProps } = getImageProps({
    alt: imageAlt,
    className: "marketing-editorial-story__image",
    height: imageHeight,
    quality: 90,
    sizes: desktopSizes,
    src: imageSrc,
    style: { objectPosition: imagePosition },
    width: imageWidth,
  });
  const mobileImageProps = mobileImageSrc
    ? getImageProps({
        alt: imageAlt,
        className: "marketing-editorial-story__image",
        height: mobileImageHeight,
        quality: 90,
        sizes: "(max-width: 736px) calc(125vw - 1.5625rem), calc(100vw - 2rem)",
        src: mobileImageSrc,
        style: { objectPosition: mobileImagePosition },
        width: mobileImageWidth,
      }).props
    : null;

  return (
    <section className="marketing-section marketing-editorial-story">
      <div
        className="marketing-container marketing-editorial-story__panel"
        data-layout={layout}
        data-media-side={mediaSide}
        data-image-kind={imageKind}
        data-motion="surface"
        data-pointer-field
        data-spatial-stage="editorial"
        data-tone={tone}
      >
        <figure
          className="marketing-editorial-story__media"
          data-motion="slide-inline"
          data-spatial-scroll="editorial-media"
        >
          <picture className="marketing-editorial-story__picture">
            {mobileImageProps ? (
              <source
                media="(max-width: 62rem)"
                sizes={mobileImageProps.sizes}
                srcSet={mobileImageProps.srcSet}
              />
            ) : null}
            <img {...desktopImageProps} alt={imageAlt} />
          </picture>
          <figcaption className="marketing-editorial-story__caption">
            {caption}
          </figcaption>
        </figure>
        <div className="marketing-editorial-story__copy" data-motion="heading">
          <p className="marketing-eyebrow">{eyebrow}</p>
          <h2>{title}</h2>
          <p>{description}</p>
          <ul>
            {points.map((point) => (
              <li key={point}>
                <CheckCircle2 aria-hidden="true" size={18} strokeWidth={2} />
                <span>{point}</span>
              </li>
            ))}
          </ul>
          {action ? (
            <Link
              className={
                action.variant === "secondary"
                  ? "marketing-button marketing-button--secondary"
                  : "marketing-button marketing-button--primary"
              }
              data-magnetic={action.variant === "secondary" ? undefined : true}
              href={action.href}
            >
              {action.label}
              <ArrowRight aria-hidden="true" size={17} />
            </Link>
          ) : null}
        </div>
      </div>
    </section>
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
        data-pointer-field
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
            data-magnetic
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
