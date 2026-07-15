import { en } from "@stayza/i18n";

import { AuthSurface } from "../../../features/auth/auth-surface";
import { RegisterForm } from "../../../features/auth/register-form";

export default function RegisterPage() {
  return (
    <AuthSurface
      description={en.auth.register.description}
      footer={
        <p>
          {en.auth.register.signInPrompt}{" "}
          <a className="stayza-auth-inline-link" href="/login">
            {en.auth.register.signInLink}
          </a>
        </p>
      }
      title={en.auth.register.title}
    >
      <RegisterForm />
    </AuthSurface>
  );
}
