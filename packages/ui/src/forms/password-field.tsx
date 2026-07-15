"use client";

import { Eye, EyeOff } from "lucide-react";
import { forwardRef, type InputHTMLAttributes, useState } from "react";

export interface PasswordFieldProps extends Omit<
  InputHTMLAttributes<HTMLInputElement>,
  "children" | "type"
> {
  error?: string;
  hideLabel?: string;
  hint?: string;
  label: string;
  showLabel?: string;
}

export const PasswordField = forwardRef<HTMLInputElement, PasswordFieldProps>(
  function PasswordField(
    {
      error,
      hideLabel = "Hide password",
      hint,
      id,
      label,
      required,
      showLabel = "Show password",
      ...inputProps
    },
    ref,
  ) {
    if (id === undefined) throw new Error("PasswordField requires a stable id");
    const [visible, setVisible] = useState(false);
    const hintId = hint === undefined ? undefined : `${id}-hint`;
    const errorId = error === undefined ? undefined : `${id}-error`;
    const describedBy =
      [hintId, errorId].filter(Boolean).join(" ") || undefined;
    const ToggleIcon = visible ? EyeOff : Eye;

    return (
      <div className="stayza-field">
        <label htmlFor={id}>
          <span>{label}</span>
          {required ? <span aria-hidden="true"> *</span> : null}
        </label>
        {hint === undefined ? null : (
          <p className="stayza-field__hint" id={hintId}>
            {hint}
          </p>
        )}
        <div className="stayza-password-control">
          <input
            {...inputProps}
            aria-describedby={describedBy}
            aria-invalid={error === undefined ? undefined : true}
            id={id}
            ref={ref}
            required={required}
            type={visible ? "text" : "password"}
          />
          <button
            aria-label={visible ? hideLabel : showLabel}
            className="stayza-password-control__toggle"
            onClick={() => setVisible((current) => !current)}
            type="button"
          >
            <ToggleIcon aria-hidden="true" size={18} />
            <span>{visible ? "Hide" : "Show"}</span>
          </button>
        </div>
        {error === undefined ? null : (
          <p className="stayza-field__error" id={errorId}>
            {error}
          </p>
        )}
      </div>
    );
  },
);
