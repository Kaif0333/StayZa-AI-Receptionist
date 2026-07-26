import Link from "next/link";
import { ArrowUpRight, Building2, FlaskConical, Mail } from "lucide-react";

function getPublicContactEmail() {
  const value = process.env.NEXT_PUBLIC_STAYZA_CONTACT_EMAIL?.trim();
  return value && /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(value) ? value : null;
}

export function ContactBoundary() {
  const contactEmail = getPublicContactEmail();

  return (
    <div className="marketing-contact-boundary">
      <div className="marketing-contact-boundary__icon">
        <Mail aria-hidden="true" size={28} />
      </div>
      <div>
        <p className="marketing-eyebrow">Business enquiries only</p>
        <h2>Choose the conversation that matches your property.</h2>
        <p>
          StayZa keeps guided-demo requests and Founding Hotel discovery
          separate so you can share only the minimum relevant business context.
        </p>
        <div className="marketing-contact-choices">
          <Link href="/demo#guided-demo-request">
            <FlaskConical aria-hidden="true" size={20} />
            <span>
              <strong>Request a guided demo</strong>
              <small>Discuss the product and your enquiry workflow</small>
            </span>
            <ArrowUpRight aria-hidden="true" size={18} />
          </Link>
          <Link href="/founding-hotels#founding-hotel-enquiry">
            <Building2 aria-hidden="true" size={20} />
            <span>
              <strong>Founding Hotel discovery</strong>
              <small>Review fit before any pilot conversation</small>
            </span>
            <ArrowUpRight aria-hidden="true" size={18} />
          </Link>
        </div>
        {contactEmail ? (
          <p className="marketing-contact-boundary__email">
            Have another business question? Email{" "}
            <a
              href={`mailto:${contactEmail}?subject=StayZa%20business%20enquiry`}
            >
              {contactEmail}
            </a>
            .
          </p>
        ) : null}
        <p className="marketing-lead-safety-copy">
          Do not send guest, booking, payment, identity, room, rate, policy,
          credential, secret, or hotel-operational data. Read the{" "}
          <Link href="/privacy">privacy notice</Link> before sharing business
          details.
        </p>
        <p className="marketing-contact-boundary__help">
          Existing authorised hotel users should use the separate{" "}
          <Link href="/login">hotel sign-in</Link> path.
        </p>
      </div>
    </div>
  );
}
