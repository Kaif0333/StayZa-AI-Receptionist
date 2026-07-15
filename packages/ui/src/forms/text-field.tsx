import { forwardRef, type InputHTMLAttributes } from "react";

export interface TextFieldProps extends Omit<
  InputHTMLAttributes<HTMLInputElement>,
  "children"
> {
  error?: string;
  hint?: string;
  label: string;
}

export const TextField = forwardRef<HTMLInputElement, TextFieldProps>(
  function TextField(
    { error, hint, id, label, required, type = "text", ...inputProps },
    ref,
  ) {
    if (id === undefined) throw new Error("TextField requires a stable id");
    const hintId = hint === undefined ? undefined : `${id}-hint`;
    const errorId = error === undefined ? undefined : `${id}-error`;
    const describedBy =
      [hintId, errorId].filter(Boolean).join(" ") || undefined;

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
        <input
          {...inputProps}
          aria-describedby={describedBy}
          aria-invalid={error === undefined ? undefined : true}
          id={id}
          ref={ref}
          required={required}
          type={type}
        />
        {error === undefined ? null : (
          <p className="stayza-field__error" id={errorId}>
            {error}
          </p>
        )}
      </div>
    );
  },
);
