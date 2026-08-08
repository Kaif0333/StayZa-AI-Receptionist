"use client";

import {
  useEffect,
  useRef,
  useState,
  type ChangeEvent,
  type FormEvent,
} from "react";
import {
  ArrowLeft,
  Check,
  CheckCircle2,
  CreditCard,
  Mail,
  Phone,
} from "lucide-react";

import { en } from "@stayza/i18n";
import {
  FormErrorSummary,
  PasswordField,
  SubmitButton,
  TextField,
  useHydrated,
} from "@stayza/ui";

import { authClient, describeAuthFailure } from "./api";

type ContactMethod = "email" | "phone";
type RegistrationStep = "details" | "security";

interface RegisterFormProps {
  readonly phoneRegistrationEnabled?: boolean;
}

const emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
const e164Pattern = /^\+[1-9][0-9]{7,14}$/;
const controlCharacterPattern = /[\u0000-\u001f\u007f]/;

function isValidPhoneInput(value: string): boolean {
  let compact = value.trim().replace(/[ .()-]/g, "");
  if (compact.startsWith("00")) compact = `+${compact.slice(2)}`;
  else if (
    compact.startsWith("0") &&
    compact.length === 11 &&
    /^\d+$/.test(compact.slice(1))
  ) {
    compact = `+91${compact.slice(1)}`;
  } else if (compact.length === 10 && /^[6-9]\d{9}$/.test(compact)) {
    compact = `+91${compact}`;
  } else if (compact.length === 12 && /^91\d{10}$/.test(compact)) {
    compact = `+${compact}`;
  }
  return e164Pattern.test(compact);
}

function isValidNewPassword(value: string): boolean {
  return (
    value.length >= 15 &&
    value.length <= 128 &&
    !controlCharacterPattern.test(value)
  );
}

export function RegisterForm({
  phoneRegistrationEnabled = false,
}: RegisterFormProps) {
  const hydrated = useHydrated();
  const [step, setStep] = useState<RegistrationStep>("details");
  const [contactMethod, setContactMethod] = useState<ContactMethod>("email");
  const activeContactMethod: ContactMethod = phoneRegistrationEnabled
    ? contactMethod
    : "email";
  const [organizationName, setOrganizationName] = useState("");
  const [email, setEmail] = useState("");
  const [phone, setPhone] = useState("");
  const [password, setPassword] = useState("");
  const [fieldErrors, setFieldErrors] = useState<Record<string, string>>({});
  const [messages, setMessages] = useState<string[]>([]);
  const [pending, setPending] = useState(false);
  const [success, setSuccess] = useState(false);
  const [resendPending, setResendPending] = useState(false);
  const [resendMessage, setResendMessage] = useState("");
  const [resendErrors, setResendErrors] = useState<string[]>([]);
  const detailsHeadingRef = useRef<HTMLParagraphElement>(null);
  const securityHeadingRef = useRef<HTMLParagraphElement>(null);
  const successRef = useRef<HTMLElement>(null);
  const previousStep = useRef<RegistrationStep>(step);

  useEffect(() => {
    if (success) {
      successRef.current?.focus();
      return;
    }
    if (previousStep.current === step) return;
    previousStep.current = step;
    if (step === "details") detailsHeadingRef.current?.focus();
    else securityHeadingRef.current?.focus();
  }, [step, success]);

  function updateContactMethod(event: ChangeEvent<HTMLInputElement>) {
    const requestedMethod = event.currentTarget.value as ContactMethod;
    if (requestedMethod === "phone" && !phoneRegistrationEnabled) return;
    setContactMethod(requestedMethod);
    setFieldErrors({});
    setMessages([]);
  }

  function validateDetails(): boolean {
    const nextErrors: Record<string, string> = {};
    const nextMessages: string[] = [];
    const normalizedOrganization = organizationName.trim();
    const normalizedEmail = email.trim();

    if (normalizedOrganization.length < 2) {
      nextErrors.organization_name = en.auth.register.organizationRequired;
      nextMessages.push(en.auth.register.organizationRequired);
    }
    if (activeContactMethod === "email") {
      if (normalizedEmail === "") {
        nextErrors.email = en.auth.register.emailRequired;
        nextMessages.push(en.auth.register.emailRequired);
      } else if (!emailPattern.test(normalizedEmail)) {
        nextErrors.email = en.auth.register.emailInvalid;
        nextMessages.push(en.auth.register.emailInvalid);
      }
    } else if (phone.trim() === "") {
      nextErrors.phone = en.auth.register.phoneRequired;
      nextMessages.push(en.auth.register.phoneRequired);
    } else if (!isValidPhoneInput(phone)) {
      nextErrors.phone = en.auth.register.phoneInvalid;
      nextMessages.push(en.auth.register.phoneInvalid);
    }

    setFieldErrors(nextErrors);
    setMessages(nextMessages);
    return nextMessages.length === 0;
  }

  async function handleSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    if (pending) return;
    setFieldErrors({});
    setMessages([]);
    setSuccess(false);

    if (step === "details") {
      if (!validateDetails()) return;
      setStep("security");
      return;
    }

    if (!isValidNewPassword(password)) {
      setFieldErrors({ password: en.auth.passwordHint });
      setMessages([en.auth.passwordHint]);
      return;
    }

    setPending(true);
    try {
      await authClient.request("register_api_v1_auth_register_post", {
        body: {
          email: activeContactMethod === "email" ? email.trim() : null,
          organization_name: organizationName.trim(),
          password,
          phone: activeContactMethod === "phone" ? phone.trim() : null,
        },
      });
      setPassword("");
      setSuccess(true);
    } catch (error) {
      const failure = describeAuthFailure(error);
      setMessages(failure.messages);
      setFieldErrors(failure.fieldErrors);
      if (
        ["organization_name", "email", "phone"].some(
          (field) => failure.fieldErrors[field] !== undefined,
        )
      ) {
        setStep("details");
      }
    } finally {
      setPending(false);
    }
  }

  async function handleResend() {
    if (resendPending) return;
    setResendPending(true);
    setResendMessage("");
    setResendErrors([]);

    try {
      const identifier =
        activeContactMethod === "email" ? email.trim() : phone.trim();
      const response = await authClient.request(
        "resend_verification_api_v1_auth_verification_resend_post",
        { body: { identifier } },
      );
      setResendMessage(
        response.data.message ?? en.auth.register.resendAccepted,
      );
    } catch (error) {
      setResendErrors(describeAuthFailure(error).messages);
    } finally {
      setResendPending(false);
    }
  }

  if (success) {
    return (
      <section
        aria-label={en.auth.register.successTitle}
        className="stayza-auth-complete"
        ref={successRef}
        role="status"
        tabIndex={-1}
      >
        <span className="stayza-auth-complete__icon">
          <CheckCircle2 aria-hidden="true" size={26} strokeWidth={2} />
        </span>
        <div>
          <p className="stayza-auth-complete__eyebrow">
            {en.auth.register.successTitle}
          </p>
          <h2>{en.auth.register.success}</h2>
          <p>{en.auth.register.successNext}</p>
        </div>
        <a className="stayza-primary-button" href="/login">
          {en.auth.register.continueToSignIn}
        </a>
        <div className="stayza-auth-complete__resend">
          <p>{en.auth.register.resendHint}</p>
          <button
            className="stayza-secondary-button"
            disabled={resendPending}
            onClick={handleResend}
            type="button"
          >
            {resendPending
              ? en.auth.register.resendPending
              : en.auth.register.resend}
          </button>
          {resendMessage ? (
            <p aria-live="polite" className="stayza-auth-complete__feedback">
              {resendMessage}
            </p>
          ) : null}
          <FormErrorSummary errors={resendErrors} title={en.auth.errorTitle} />
        </div>
        <p className="stayza-auth-payment-note">
          <CreditCard aria-hidden="true" size={17} />
          {en.auth.register.paymentNote}
        </p>
      </section>
    );
  }

  return (
    <form
      className="stayza-auth-form"
      method="post"
      noValidate
      onSubmit={handleSubmit}
    >
      <div
        aria-label={en.auth.register.progressLabel}
        className="stayza-auth-progress"
      >
        <p aria-live="polite">
          {step === "details"
            ? en.auth.register.stepOne
            : en.auth.register.stepTwo}
        </p>
        <ol>
          <li
            aria-current={step === "details" ? "step" : undefined}
            data-complete={step === "security"}
          >
            <span aria-hidden="true">
              {step === "security" ? <Check size={14} /> : "1"}
            </span>
            {en.auth.register.detailsStep}
          </li>
          <li aria-current={step === "security" ? "step" : undefined}>
            <span aria-hidden="true">2</span>
            {en.auth.register.securityStep}
          </li>
        </ol>
      </div>

      <FormErrorSummary errors={messages} title={en.auth.errorTitle} />

      {step === "details" ? (
        <div className="stayza-auth-step" data-step="details">
          <p
            className="stayza-auth-step__heading"
            ref={detailsHeadingRef}
            tabIndex={-1}
          >
            {en.auth.register.detailsStep}
          </p>
          <TextField
            autoComplete="organization"
            error={fieldErrors.organization_name}
            hint={en.auth.register.organizationHint}
            id="register-organization"
            label={en.auth.register.organizationLabel}
            name="organization_name"
            onChange={(event) => setOrganizationName(event.currentTarget.value)}
            required
            value={organizationName}
          />
          {phoneRegistrationEnabled ? (
            <fieldset className="stayza-contact-method">
              <legend>{en.auth.register.contactMethodLegend}</legend>
              <p>{en.auth.register.contactMethodHint}</p>
              <div className="stayza-contact-method__options">
                <label>
                  <input
                    checked={activeContactMethod === "email"}
                    name="contact_method"
                    onChange={updateContactMethod}
                    type="radio"
                    value="email"
                  />
                  <Mail aria-hidden="true" size={18} />
                  <span>{en.auth.register.emailChoice}</span>
                </label>
                <label>
                  <input
                    checked={activeContactMethod === "phone"}
                    name="contact_method"
                    onChange={updateContactMethod}
                    type="radio"
                    value="phone"
                  />
                  <Phone aria-hidden="true" size={18} />
                  <span>{en.auth.register.phoneChoice}</span>
                </label>
              </div>
            </fieldset>
          ) : null}
          {activeContactMethod === "email" ? (
            <TextField
              autoComplete="email"
              error={fieldErrors.email}
              hint={en.auth.register.emailInputHint}
              id="register-email"
              label={en.auth.register.emailLabel}
              name="email"
              onChange={(event) => setEmail(event.currentTarget.value)}
              required
              type="email"
              value={email}
            />
          ) : (
            <TextField
              autoComplete="tel"
              error={fieldErrors.phone}
              hint={en.auth.register.phoneInputHint}
              id="register-phone"
              inputMode="tel"
              label={en.auth.register.phoneInputLabel}
              name="phone"
              onChange={(event) => setPhone(event.currentTarget.value)}
              required
              type="tel"
              value={phone}
            />
          )}
        </div>
      ) : (
        <div className="stayza-auth-step" data-step="security">
          <p
            className="stayza-auth-step__heading"
            ref={securityHeadingRef}
            tabIndex={-1}
          >
            {en.auth.register.securityStep}
          </p>
          <div className="stayza-account-review">
            <p>{en.auth.register.reviewTitle}</p>
            <dl>
              <div>
                <dt>{en.auth.register.organizationLabel}</dt>
                <dd>{organizationName.trim()}</dd>
              </div>
              <div>
                <dt>{en.auth.register.verifyUsing}</dt>
                <dd>
                  {activeContactMethod === "email"
                    ? email.trim()
                    : phone.trim()}
                </dd>
              </div>
            </dl>
          </div>
          <PasswordField
            autoComplete="new-password"
            error={fieldErrors.password}
            hideLabel={en.auth.hidePassword}
            hint={en.auth.passwordHint}
            id="register-password"
            label={en.auth.register.passwordLabel}
            maxLength={128}
            minLength={15}
            name="password"
            onChange={(event) => setPassword(event.currentTarget.value)}
            required
            showLabel={en.auth.showPassword}
            value={password}
          />
          <p className="stayza-auth-payment-note">
            <CreditCard aria-hidden="true" size={17} />
            {en.auth.register.paymentNote}
          </p>
          <button
            className="stayza-auth-back-button"
            disabled={pending}
            onClick={() => {
              setFieldErrors({});
              setMessages([]);
              setStep("details");
            }}
            type="button"
          >
            <ArrowLeft aria-hidden="true" size={17} />
            {en.auth.register.back}
          </button>
        </div>
      )}

      <SubmitButton
        disabled={!hydrated}
        idleLabel={
          step === "details"
            ? en.auth.register.continue
            : en.auth.register.submit
        }
        pending={pending}
        pendingLabel={en.auth.register.pending}
      />
    </form>
  );
}
