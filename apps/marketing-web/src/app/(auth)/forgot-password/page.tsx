import { en } from "@stayza/i18n";

import { AuthSurface } from "../../../features/auth/auth-surface";
import { ForgotPasswordForm } from "../../../features/auth/forgot-password-form";

export default function ForgotPasswordPage() {
  return (
    <AuthSurface
      description={en.auth.forgot.description}
      footer={
        <a className="stayza-auth-inline-link" href="/login">
          {en.auth.forgot.back}
        </a>
      }
      title={en.auth.forgot.title}
    >
      <ForgotPasswordForm />
    </AuthSurface>
  );
}
