"use client";

import {
  forwardRef,
  useEffect,
  useImperativeHandle,
  useRef,
  type ButtonHTMLAttributes,
} from "react";
import { AlertCircle, CheckCircle2, LoaderCircle } from "lucide-react";

export interface FormErrorSummaryProps {
  errors: readonly string[];
  title: string;
}

export const FormErrorSummary = forwardRef<
  HTMLDivElement,
  FormErrorSummaryProps
>(function FormErrorSummary({ errors, title }, forwardedRef) {
  const summaryRef = useRef<HTMLDivElement>(null);
  useImperativeHandle(forwardedRef, () => summaryRef.current as HTMLDivElement);

  useEffect(() => {
    if (errors.length > 0) summaryRef.current?.focus();
  }, [errors]);

  if (errors.length === 0) return null;
  return (
    <div
      className="stayza-form-alert stayza-form-alert--error"
      ref={summaryRef}
      role="alert"
      tabIndex={-1}
    >
      <AlertCircle aria-hidden="true" size={20} />
      <div>
        <strong>{title}</strong>
        <ul>
          {errors.map((error) => (
            <li key={error}>{error}</li>
          ))}
        </ul>
      </div>
    </div>
  );
});

export interface FormStatusProps {
  message?: string;
  tone: "error" | "success";
}

export function FormStatus({ message, tone }: FormStatusProps) {
  if (message === undefined) return null;
  const Icon = tone === "success" ? CheckCircle2 : AlertCircle;
  return (
    <div
      className={`stayza-form-alert stayza-form-alert--${tone}`}
      role={tone === "error" ? "alert" : "status"}
    >
      <Icon aria-hidden="true" size={20} />
      <p>{message}</p>
    </div>
  );
}

export interface SubmitButtonProps extends Omit<
  ButtonHTMLAttributes<HTMLButtonElement>,
  "children"
> {
  idleLabel: string;
  pending?: boolean;
  pendingLabel: string;
}

export function SubmitButton({
  disabled,
  idleLabel,
  pending = false,
  pendingLabel,
  ...buttonProps
}: SubmitButtonProps) {
  return (
    <button
      {...buttonProps}
      aria-disabled={disabled || pending}
      className="stayza-primary-button"
      disabled={disabled || pending}
      type="submit"
    >
      {pending ? (
        <LoaderCircle
          aria-hidden="true"
          className="stayza-button-spinner"
          size={19}
        />
      ) : null}
      <span>{pending ? pendingLabel : idleLabel}</span>
    </button>
  );
}
