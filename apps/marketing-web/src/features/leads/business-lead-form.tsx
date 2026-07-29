"use client";

import Link from "next/link";
import {
  ArrowUpRight,
  CheckCircle2,
  LockKeyhole,
  Send,
  ShieldAlert,
} from "lucide-react";
import { type FormEvent, useId, useRef, useState } from "react";

import { dispatchPublicAnalyticsEvent } from "../analytics/analytics-events";
import type { PublicLeadIntakeConfig } from "./lead-intake-config";

export type BusinessLeadType = "demo" | "founding_hotel";

interface BusinessLeadFormProps {
  config: PublicLeadIntakeConfig;
  leadType: BusinessLeadType;
}

interface CsrfPayload {
  csrf_token?: unknown;
}

const CONSENT_VERSION = "stayza-business-contact-v1";
const REQUEST_TIMEOUT_MS = 12_000;

const formCopy = {
  demo: {
    description:
      "Share a small amount of business context and the StayZa team can arrange a founder-led product walkthrough. This is a discussion request, not account activation.",
    eyebrow: "Guided product walkthrough",
    purpose: "guided_demo_request",
    submitLabel: "Request a guided demo",
    title: "See how the product could fit your enquiry workflow.",
  },
  founding_hotel: {
    description:
      "Share high-level property context so the StayZa team can assess discovery fit. Submitting does not guarantee selection, a pilot, or deployment.",
    eyebrow: "Founding Hotel discovery",
    purpose: "founding_hotel_discovery",
    submitLabel: "Request a founding-hotel conversation",
    title: "Start with a careful business-fit conversation.",
  },
} as const;

function createIdempotencyKey() {
  if (typeof globalThis.crypto?.randomUUID === "function") {
    return globalThis.crypto.randomUUID();
  }

  const bytes = new Uint8Array(16);
  globalThis.crypto.getRandomValues(bytes);
  bytes[6] = ((bytes[6] ?? 0) & 0x0f) | 0x40;
  bytes[8] = ((bytes[8] ?? 0) & 0x3f) | 0x80;
  const hexadecimal = Array.from(bytes, (value) =>
    value.toString(16).padStart(2, "0"),
  ).join("");
  return `${hexadecimal.slice(0, 8)}-${hexadecimal.slice(8, 12)}-${hexadecimal.slice(12, 16)}-${hexadecimal.slice(16, 20)}-${hexadecimal.slice(20)}`;
}

async function readCsrfToken(apiBaseUrl: string, signal: AbortSignal) {
  const response = await fetch(`${apiBaseUrl}/api/v1/security/csrf`, {
    cache: "no-store",
    credentials: "include",
    headers: { Accept: "application/json" },
    method: "GET",
    referrerPolicy: "no-referrer",
    signal,
  });

  if (!response.ok) {
    throw new Error("csrf_unavailable");
  }

  const payload = (await response.json()) as CsrfPayload;
  if (typeof payload.csrf_token !== "string" || payload.csrf_token.length < 1) {
    throw new Error("csrf_invalid_response");
  }

  return payload.csrf_token;
}

async function readErrorCode(response: Response) {
  try {
    const payload = (await response.json()) as {
      error?: { code?: unknown };
    };
    return typeof payload.error?.code === "string" ? payload.error.code : null;
  } catch {
    return null;
  }
}

async function postBusinessLead({
  apiBaseUrl,
  body,
  idempotencyKey,
  signal,
}: {
  apiBaseUrl: string;
  body: string;
  idempotencyKey: string;
  signal: AbortSignal;
}) {
  const send = async (csrfToken: string) =>
    fetch(`${apiBaseUrl}/api/v1/public/leads`, {
      body,
      credentials: "include",
      headers: {
        Accept: "application/json",
        "Content-Type": "application/json",
        "Idempotency-Key": idempotencyKey,
        "X-CSRF-Token": csrfToken,
      },
      method: "POST",
      referrerPolicy: "no-referrer",
      signal,
    });

  let csrfToken = await readCsrfToken(apiBaseUrl, signal);
  let response = await send(csrfToken);
  if (
    response.status === 403 &&
    (await readErrorCode(response)) === "CSRF_INVALID"
  ) {
    csrfToken = await readCsrfToken(apiBaseUrl, signal);
    response = await send(csrfToken);
  }

  return response;
}

function safeMailto(contactEmail: string) {
  return `mailto:${contactEmail}?subject=${encodeURIComponent("StayZa business enquiry")}`;
}

function DisabledLeadIntake({
  contactEmail,
}: Pick<PublicLeadIntakeConfig, "contactEmail">) {
  return (
    <div className="marketing-lead-unavailable">
      <span className="marketing-lead-unavailable__icon">
        <LockKeyhole aria-hidden="true" size={26} />
      </span>
      <div>
        <p className="marketing-eyebrow">Privacy-first contact</p>
        <h2>Online requests are paused</h2>
        <p>
          We only open this form when secure business-contact intake is
          available. You can still explore the product and return when online
          enquiries resume.
        </p>
        {contactEmail ? (
          <a
            className="marketing-button marketing-button--primary"
            href={safeMailto(contactEmail)}
          >
            Email the StayZa team
            <ArrowUpRight aria-hidden="true" size={17} />
          </a>
        ) : (
          <p className="marketing-lead-unavailable__return">
            No verified public email is shown here, so this page will not guess
            or expose an unapproved contact address.
          </p>
        )}
        <p className="marketing-lead-safety-copy">
          Do not send guest, booking, payment, identity, room, rate, policy,
          credential, secret, or hotel-operational data through any public
          channel. Read the <Link href="/privacy">privacy notice</Link>.
        </p>
      </div>
    </div>
  );
}

function requiredText(formData: FormData, name: string) {
  const value = formData.get(name);
  return typeof value === "string" ? value.trim() : "";
}

export function BusinessLeadForm({ config, leadType }: BusinessLeadFormProps) {
  const copy = formCopy[leadType];
  const idPrefix = useId().replaceAll(":", "");
  const formRef = useRef<HTMLFormElement>(null);
  const feedbackRef = useRef<HTMLDivElement>(null);
  const submittingRef = useRef(false);
  const startedRef = useRef(false);
  const [consentGiven, setConsentGiven] = useState(false);
  const [feedback, setFeedback] = useState<"error" | "idle" | "success">(
    "idle",
  );
  const [submitting, setSubmitting] = useState(false);

  if (!config.enabled || !config.apiBaseUrl) {
    return <DisabledLeadIntake contactEmail={config.contactEmail} />;
  }

  async function handleSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    if (submittingRef.current || !config.apiBaseUrl || !consentGiven) {
      return;
    }

    const form = event.currentTarget;
    if (!form.reportValidity()) {
      return;
    }

    submittingRef.current = true;
    setSubmitting(true);
    setFeedback("idle");
    const formData = new FormData(form);
    const payload = {
      business_need: requiredText(formData, "business_need"),
      business_phone: requiredText(formData, "business_phone"),
      city_state: requiredText(formData, "city_state"),
      consent_given: true,
      consent_version: CONSENT_VERSION,
      contact_name: requiredText(formData, "contact_name"),
      current_enquiry_channel: requiredText(
        formData,
        "current_enquiry_channel",
      ),
      lead_type: leadType,
      preferred_contact_method: requiredText(
        formData,
        "preferred_contact_method",
      ),
      property_name: requiredText(formData, "property_name"),
      property_type: requiredText(formData, "property_type"),
      purpose: copy.purpose,
      room_count_band: requiredText(formData, "room_count_band"),
      website: requiredText(formData, "website"),
      work_email: requiredText(formData, "work_email"),
    };
    const controller = new AbortController();
    const timeout = window.setTimeout(
      () => controller.abort(),
      REQUEST_TIMEOUT_MS,
    );

    try {
      const response = await postBusinessLead({
        apiBaseUrl: config.apiBaseUrl,
        body: JSON.stringify(payload),
        idempotencyKey: createIdempotencyKey(),
        signal: controller.signal,
      });

      if (!response.ok) {
        throw new Error("lead_request_rejected");
      }

      form.reset();
      startedRef.current = false;
      setConsentGiven(false);
      setFeedback("success");
      dispatchPublicAnalyticsEvent("lead_form_submitted");
    } catch {
      setFeedback("error");
    } finally {
      window.clearTimeout(timeout);
      submittingRef.current = false;
      setSubmitting(false);
      window.requestAnimationFrame(() => feedbackRef.current?.focus());
    }
  }

  return (
    <div className="marketing-lead-card">
      <div className="marketing-lead-card__intro">
        <span className="marketing-lead-card__icon">
          <Send aria-hidden="true" size={25} />
        </span>
        <div>
          <p className="marketing-eyebrow">{copy.eyebrow}</p>
          <h2>{copy.title}</h2>
          <p>{copy.description}</p>
        </div>
      </div>

      <form
        aria-busy={submitting}
        className="marketing-lead-form"
        noValidate={false}
        onFocusCapture={() => {
          if (!startedRef.current) {
            startedRef.current = true;
            dispatchPublicAnalyticsEvent("lead_form_started");
          }
        }}
        onSubmit={handleSubmit}
        ref={formRef}
      >
        <div className="marketing-form-grid">
          <div className="marketing-field">
            <label htmlFor={`${idPrefix}-contact-name`}>Your name</label>
            <input
              autoComplete="name"
              id={`${idPrefix}-contact-name`}
              maxLength={100}
              minLength={2}
              name="contact_name"
              required
              type="text"
            />
          </div>
          <div className="marketing-field">
            <label htmlFor={`${idPrefix}-work-email`}>Work email</label>
            <input
              autoComplete="email"
              id={`${idPrefix}-work-email`}
              maxLength={254}
              name="work_email"
              required
              type="email"
            />
          </div>
          <div className="marketing-field">
            <label htmlFor={`${idPrefix}-business-phone`}>Business phone</label>
            <input
              autoComplete="tel"
              id={`${idPrefix}-business-phone`}
              inputMode="tel"
              maxLength={24}
              minLength={7}
              name="business_phone"
              pattern="[0-9+() .-]{7,24}"
              required
              type="tel"
            />
          </div>
          <div className="marketing-field">
            <label htmlFor={`${idPrefix}-property-name`}>Property name</label>
            <input
              autoComplete="organization"
              id={`${idPrefix}-property-name`}
              maxLength={120}
              minLength={2}
              name="property_name"
              required
              type="text"
            />
          </div>
          <div className="marketing-field marketing-field--wide">
            <label htmlFor={`${idPrefix}-city-state`}>City and state</label>
            <input
              autoComplete="address-level2"
              id={`${idPrefix}-city-state`}
              maxLength={120}
              minLength={3}
              name="city_state"
              placeholder="For example, Mangaluru, Karnataka"
              required
              type="text"
            />
          </div>
          <div className="marketing-field">
            <label htmlFor={`${idPrefix}-property-type`}>Property type</label>
            <select
              defaultValue=""
              id={`${idPrefix}-property-type`}
              name="property_type"
              required
            >
              <option disabled value="">
                Select a property type
              </option>
              <option value="hotel">Hotel</option>
              <option value="resort">Resort</option>
              <option value="villa">Villa</option>
              <option value="lodge">Lodge</option>
              <option value="hostel">Hostel</option>
              <option value="pg">Paying guest accommodation</option>
              <option value="service_apartment">Service apartment</option>
              <option value="other">Other</option>
            </select>
          </div>
          <div className="marketing-field">
            <label htmlFor={`${idPrefix}-room-count`}>
              Approximate room count
            </label>
            <select
              defaultValue=""
              id={`${idPrefix}-room-count`}
              name="room_count_band"
              required
            >
              <option disabled value="">
                Select a room band
              </option>
              <option value="1_14">1-14 rooms</option>
              <option value="15_30">15-30 rooms</option>
              <option value="31_50">31-50 rooms</option>
              <option value="51_100">51-100 rooms</option>
              <option value="101_plus">101+ rooms</option>
              <option value="unknown">Not sure yet</option>
            </select>
          </div>
          <div className="marketing-field">
            <label htmlFor={`${idPrefix}-enquiry-channel`}>
              Where enquiries arrive today
            </label>
            <select
              defaultValue=""
              id={`${idPrefix}-enquiry-channel`}
              name="current_enquiry_channel"
              required
            >
              <option disabled value="">
                Select the main channel
              </option>
              <option value="phone">Phone</option>
              <option value="whatsapp">WhatsApp</option>
              <option value="website">Website</option>
              <option value="ota">OTA</option>
              <option value="mixed">A mix of channels</option>
              <option value="other">Other</option>
            </select>
          </div>
          <div className="marketing-field">
            <label htmlFor={`${idPrefix}-preferred-contact`}>
              How should we contact you?
            </label>
            <select
              defaultValue=""
              id={`${idPrefix}-preferred-contact`}
              name="preferred_contact_method"
              required
            >
              <option disabled value="">
                Select one
              </option>
              <option value="email">Email</option>
              <option value="phone">Phone call</option>
              <option value="whatsapp">WhatsApp</option>
            </select>
          </div>
          <div className="marketing-field marketing-field--wide">
            <label htmlFor={`${idPrefix}-business-need`}>
              What would you like StayZa to understand?
            </label>
            <textarea
              aria-describedby={`${idPrefix}-business-need-help`}
              id={`${idPrefix}-business-need`}
              maxLength={500}
              minLength={10}
              name="business_need"
              placeholder="For example, we want to understand how missed evening enquiries could be handled."
              required
              rows={5}
            />
            <span
              className="marketing-field__help"
              id={`${idPrefix}-business-need-help`}
            >
              High-level business context only, up to 500 characters.
            </span>
          </div>
        </div>

        <div aria-hidden="true" className="marketing-honeypot">
          <label htmlFor={`${idPrefix}-website`}>Leave this field blank</label>
          <input
            autoComplete="off"
            id={`${idPrefix}-website`}
            name="website"
            tabIndex={-1}
            type="text"
          />
        </div>

        <div className="marketing-lead-warning" role="note">
          <ShieldAlert aria-hidden="true" size={19} />
          <p>
            Do not include guest names or contact details, bookings, room
            inventory, rates, policies, payment information, identity documents,
            credentials, secrets, production links, or operational logs.
          </p>
        </div>

        <label className="marketing-consent">
          <input
            checked={consentGiven}
            name="consent_given"
            onChange={(event) => setConsentGiven(event.currentTarget.checked)}
            required
            type="checkbox"
          />
          <span>
            I agree that StayZa may use these business contact details to
            respond to this request. I understand this does not create an
            account, booking, pilot, or service agreement. Read the{" "}
            <Link href="/privacy">privacy notice</Link>.
          </span>
        </label>

        <div className="marketing-lead-form__submit">
          <button
            className="marketing-button marketing-button--primary"
            disabled={submitting || !consentGiven}
            type="submit"
          >
            {submitting ? "Sending securely..." : copy.submitLabel}
            <Send aria-hidden="true" size={17} />
          </button>
          <p>
            Your details are sent only when you submit. Form contents never
            enter analytics or browser storage, and the form makes no silent
            retries.
          </p>
        </div>

        {feedback === "success" ? (
          <div
            aria-label="Request received"
            className="marketing-lead-feedback"
            data-state="success"
            ref={feedbackRef}
            role="status"
            tabIndex={-1}
          >
            <CheckCircle2 aria-hidden="true" size={21} />
            <div>
              <strong>Thank you. Your request was received.</strong>
              <p>
                If the property is a fit, the StayZa team will follow up using
                your selected business contact method.
              </p>
            </div>
          </div>
        ) : null}

        {feedback === "error" ? (
          <div
            aria-label="Request not sent"
            className="marketing-lead-feedback"
            data-state="error"
            ref={feedbackRef}
            role="alert"
            tabIndex={-1}
          >
            <ShieldAlert aria-hidden="true" size={21} />
            <div>
              <strong>We could not send your request.</strong>
              <p>
                Nothing was saved in this browser. Please try again later
                {config.contactEmail ? (
                  <>
                    {" "}
                    or use the verified{" "}
                    <a href={safeMailto(config.contactEmail)}>business email</a>
                  </>
                ) : null}
                .
              </p>
            </div>
          </div>
        ) : null}
      </form>
    </div>
  );
}
