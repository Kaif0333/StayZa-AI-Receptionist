import {
  AudioLines,
  BedDouble,
  CalendarDays,
  CheckCircle2,
  IndianRupee,
  MessageCircleMore,
  ShieldCheck,
  UsersRound,
} from "lucide-react";

export function GuestJourneyPreview() {
  return (
    <div
      aria-label="Synthetic call-to-booking review preview"
      className="marketing-guest-journey"
      data-motion="journey"
      data-visual="call-to-review"
      role="group"
    >
      <article className="marketing-journey-call">
        <div className="marketing-journey-panel__heading">
          <span>
            <AudioLines aria-hidden="true" size={20} />
          </span>
          <div>
            <strong>Sample call</strong>
            <small>Fixed transcript · no microphone</small>
          </div>
        </div>
        <div className="marketing-journey-call__bubble" data-speaker="guest">
          <small>Synthetic guest</small>
          <p>I need one Deluxe Room for two adults for two nights.</p>
        </div>
        <div className="marketing-journey-call__bubble" data-speaker="stayza">
          <small>StayZa conversation layer</small>
          <p>I will repeat the dates and guest count before checking.</p>
        </div>
        <p className="marketing-journey-boundary">
          <ShieldCheck aria-hidden="true" size={15} />
          The conversation creates no room, quote, payment, or booking state.
        </p>
      </article>

      <article className="marketing-booking-card">
        <div className="marketing-journey-panel__heading">
          <span>
            <MessageCircleMore aria-hidden="true" size={20} />
          </span>
          <div>
            <strong>Sample booking review</strong>
            <small>Fictional message card · not sent</small>
          </div>
        </div>
        <span className="marketing-status-badge">
          Awaiting fictional review
        </span>
        <dl>
          <div>
            <dt>
              <CalendarDays aria-hidden="true" size={15} />
              Stay
            </dt>
            <dd>14–16 August 2026</dd>
          </div>
          <div>
            <dt>
              <UsersRound aria-hidden="true" size={15} />
              Guests
            </dt>
            <dd>2 adults</dd>
          </div>
          <div>
            <dt>
              <BedDouble aria-hidden="true" size={15} />
              Room
            </dt>
            <dd>1 sample Deluxe Room</dd>
          </div>
          <div>
            <dt>
              <IndianRupee aria-hidden="true" size={15} />
              Sample total
            </dt>
            <dd>₹7,000 including configured sample taxes</dd>
          </div>
        </dl>
        <p>
          A real guest would review every critical field and policy before a
          payment step. This card has no action.
        </p>
      </article>

      <article className="marketing-journey-control">
        <p className="marketing-eyebrow">Control stays visible</p>
        <h3>Four authorities, never one model guessing</h3>
        <ol>
          <li>
            <span>1</span>
            <div>
              <strong>AI clarifies</strong>
              <small>Dates, guests, needs, and consent</small>
            </div>
          </li>
          <li>
            <span>2</span>
            <div>
              <strong>Backend validates</strong>
              <small>Room, rate, tax, policy, and hold truth</small>
            </div>
          </li>
          <li>
            <span>3</span>
            <div>
              <strong>Guest reviews</strong>
              <small>Every critical field before continuation</small>
            </div>
          </li>
          <li>
            <span>4</span>
            <div>
              <strong>Hotel staff recover</strong>
              <small>Exceptions, uncertainty, callback, and handoff</small>
            </div>
          </li>
        </ol>
        <p className="marketing-journey-control__result">
          <CheckCircle2 aria-hidden="true" size={17} />
          Synthetic explanation only · no external effect
        </p>
      </article>
    </div>
  );
}
