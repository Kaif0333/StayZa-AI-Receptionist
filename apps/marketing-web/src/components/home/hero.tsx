import Image from "next/image";
import Link from "next/link";
import {
  ArrowRight,
  CalendarCheck2,
  CirclePlay,
  MessageCircleMore,
  PhoneCall,
  Sparkles,
  UserRoundCheck,
} from "lucide-react";

import { KineticHeading } from "../public-site/kinetic-heading";

const proofItems = [
  {
    Icon: PhoneCall,
    label: "AI-assisted calls",
    detail: "Hospitality enquiry support",
  },
  {
    Icon: CalendarCheck2,
    label: "Verified booking checks",
    detail: "System-sourced facts",
  },
  {
    Icon: MessageCircleMore,
    label: "WhatsApp continuation",
    detail: "Only with guest consent",
  },
  {
    Icon: UserRoundCheck,
    label: "Human handoff",
    detail: "People own exceptions",
  },
] as const;

export function HomeHero() {
  return (
    <section
      className="marketing-home-hero"
      data-motion-loop
      data-visual="resort-conversation"
    >
      <div
        className="marketing-container marketing-home-hero__frame"
        data-motion="hero"
      >
        <div className="marketing-home-hero__media" aria-hidden="true">
          <Image
            alt=""
            className="marketing-home-hero__image"
            fill
            priority
            sizes="(max-width: 768px) 100vw, 1280px"
            src="/images/marketing/stayza-resort-assistant-hero-v5.png"
          />
        </div>

        <div
          className="marketing-home-hero__content"
          data-motion="slide-inline"
        >
          <p className="marketing-home-hero__eyebrow">
            <Sparkles aria-hidden="true" size={12} strokeWidth={2.1} />
            AI front desk for modern hotels
          </p>
          <KineticHeading
            lines={[
              { text: "Answer Every Call." },
              { text: "Capture Every Opportunity." },
            ]}
          />
          <p className="marketing-home-hero__description">
            StayZa is being built to answer hotel calls, check rooms, handle
            enquiries, and continue suitable bookings through WhatsApp.
          </p>
          <div className="marketing-actions">
            <Link
              className="marketing-button marketing-button--primary"
              data-analytics-event="primary_cta"
              data-magnetic
              href="/demo"
            >
              Explore demo
              <ArrowRight aria-hidden="true" size={17} />
            </Link>
            <Link
              className="marketing-button marketing-button--secondary"
              href="/how-it-works"
            >
              <CirclePlay aria-hidden="true" size={17} />
              See how it works
            </Link>
          </div>
        </div>

        <div
          aria-label="Synthetic StayZa conversation preview"
          className="marketing-home-hero__conversation"
          role="group"
        >
          <div
            className="marketing-hero-chat marketing-hero-chat--assistant"
            data-sequence="one"
          >
            <small>StayZa</small>
            <p>Hello. How can I help with your stay today?</p>
          </div>
          <div
            className="marketing-hero-chat marketing-hero-chat--guest"
            data-sequence="two"
          >
            <small>Synthetic guest</small>
            <p>I need one room for two adults tomorrow night.</p>
          </div>
          <div
            className="marketing-hero-chat marketing-hero-chat--assistant"
            data-sequence="three"
          >
            <small>StayZa</small>
            <p>I&apos;ll check the sample property system.</p>
          </div>
          <Link
            aria-label="Open the synthetic call demo"
            className="marketing-hero-voice"
            href="/demo#interactive-demo"
            prefetch={false}
          >
            <span className="marketing-hero-voice__icon">
              <CirclePlay aria-hidden="true" size={25} strokeWidth={1.8} />
            </span>
            <span aria-hidden="true" className="marketing-hero-voice__waveform">
              <Image
                alt=""
                className="marketing-hero-voice__waveform-image"
                height={160}
                sizes="(max-width: 768px) 44px, 56px"
                src="/images/marketing/stayza-voice-waveform-v1.webp"
                width={512}
              />
            </span>
            <span className="marketing-hero-voice__copy">
              <strong>Synthetic call preview</strong>
              <small>Open the synthetic demo</small>
            </span>
            <span className="marketing-hero-voice__duration">00:12</span>
          </Link>
        </div>

        <p className="marketing-hero-note">
          <strong>Synthetic product preview</strong> — artwork and examples
          represent no live hotel, guest, provider, payment, or booking.
        </p>

        <ul
          aria-label="StayZa product principles"
          className="marketing-hero-proof"
        >
          {proofItems.map(({ Icon, label, detail }) => (
            <li data-motion="surface" key={label}>
              <span>
                <Icon aria-hidden="true" size={20} strokeWidth={1.8} />
              </span>
              <span>
                <strong>{label}</strong>
                <small>{detail}</small>
              </span>
            </li>
          ))}
        </ul>
      </div>
    </section>
  );
}
