import type { ReactNode } from "react";
import { AlertTriangle, Inbox, LoaderCircle, ShieldAlert } from "lucide-react";

export interface FoundationStateProps {
  action?: ReactNode;
  description: string;
  title: string;
  tone?: "empty" | "error" | "loading" | "permission";
}

export function FoundationState({
  action,
  description,
  title,
  tone = "empty",
}: FoundationStateProps) {
  const icons = {
    empty: Inbox,
    error: AlertTriangle,
    loading: LoaderCircle,
    permission: ShieldAlert,
  } as const;
  const Icon = icons[tone];
  return (
    <section
      aria-live={tone === "loading" ? "polite" : undefined}
      className={`stayza-foundation-state stayza-foundation-state--${tone}`}
    >
      <Icon
        aria-hidden="true"
        className={tone === "loading" ? "stayza-state-spinner" : undefined}
        size={28}
        strokeWidth={1.8}
      />
      <div>
        <h2>{title}</h2>
        <p>{description}</p>
      </div>
      {action === undefined ? null : (
        <div className="stayza-foundation-state__action">{action}</div>
      )}
    </section>
  );
}

export type PermissionStateProps = Omit<FoundationStateProps, "tone">;

export function PermissionState(props: PermissionStateProps) {
  return <FoundationState {...props} tone="permission" />;
}
