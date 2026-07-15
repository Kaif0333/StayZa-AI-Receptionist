import { Suspense } from "react";

import { en } from "@stayza/i18n";

import { AuthSurface } from "../../../features/auth/auth-surface";
import { ResetPasswordForm } from "../../../features/auth/reset-password-form";

export default function ResetPasswordPage() {
  return (
    <AuthSurface
      description={en.auth.reset.description}
      footer={
        <a className="stayza-auth-inline-link" href="/forgot-password">
          {en.auth.reset.requestNew}
        </a>
      }
      title={en.auth.reset.title}
    >
      <Suspense fallback={<p>{en.auth.reset.pending}</p>}>
        <ResetPasswordForm />
      </Suspense>
    </AuthSurface>
  );
}
