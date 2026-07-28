import Link from "next/link";
import { ArrowUpRight, Building2, FlaskConical, Mail } from "lucide-react";

import { getPublicLeadIntakeConfig } from "../../features/leads/lead-intake-config";

export function ContactBoundary() {
  const { contactEmail, enabled } = getPublicLeadIntakeConfig();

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
              <strong>
                {enabled ? "Request a guided demo" : "Explore the demo"}
              </strong>
              <small>
                {enabled
                  ? "Discuss the product and your enquiry workflow"
                  : "Walk through the complete synthetic product journey"}
              </small>
            </span>
            <ArrowUpRight aria-hidden="true" size={18} />
          </Link>
          <Link href="/founding-hotels#founding-hotel-enquiry">
            <Building2 aria-hidden="true" size={20} />
            <span>
              <strong>
                {enabled
                  ? "Founding Hotel discovery"
                  : "Review Founding Hotel fit"}
              </strong>
              <small>
                {enabled
                  ? "Review fit before any pilot conversation"
                  : "Understand the criteria before contacting the team"}
              </small>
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
