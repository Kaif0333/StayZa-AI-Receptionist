import Image from "next/image";
import Link from "next/link";
import {
  ArrowRight,
  FlaskConical,
  ShieldCheck,
  UserRoundCheck,
} from "lucide-react";

export function HomeHero() {
  return (
    <section className="marketing-home-hero">
      <div className="marketing-container marketing-home-hero__frame">
        <div className="marketing-home-hero__media" aria-hidden="true">
          <Image
            alt=""
            className="marketing-home-hero__image"
            fill
            priority
            sizes="(max-width: 768px) 100vw, 1216px"
            src="/images/marketing/stayza-resort-assistant-hero-v1.png"
          />
        </div>
        <div className="marketing-home-hero__content">
          <p className="marketing-eyebrow">AI front desk for modern hotels</p>
          <h1>
            Every enquiry, <span>handled with care.</span>
          </h1>
          <p className="marketing-home-hero__description">
            StayZa is being built to help hotel teams answer calls, use verified
            property information, and continue suitable booking journeys on
            WhatsApp—while deterministic systems and people retain control of
            every critical decision.
          </p>
          <div className="marketing-actions">
            <Link
              className="marketing-button marketing-button--primary"
              data-analytics-event="primary_cta"
              href="/demo"
            >
              Explore the synthetic demo
              <ArrowRight aria-hidden="true" size={17} />
            </Link>
            <Link
              className="marketing-button marketing-button--secondary"
              href="/founding-hotels"
            >
              Discuss a founding-hotel fit
            </Link>
          </div>
          <ul className="marketing-hero-points" aria-label="Product principles">
            <li>
              <ShieldCheck aria-hidden="true" size={14} />
              Verified system facts
            </li>
            <li>
              <UserRoundCheck aria-hidden="true" size={14} />
              Human handoff by design
            </li>
            <li>
              <FlaskConical aria-hidden="true" size={14} />
              Simulator-first today
            </li>
          </ul>
        </div>
        <div className="marketing-hero-note">
          <strong>Synthetic product preview</strong>
          <span>
            Supporting artwork only. No live robot, hotel, guest, call,
            provider, payment, or booking is represented.
          </span>
        </div>
      </div>
    </section>
  );
}
