import { Suspense } from "react";

import { en } from "@stayza/i18n";

import { AuthSurface } from "../../../features/auth/auth-surface";
import { LoginForm } from "../../../features/auth/login-form";

export default function LoginPage() {
  return (
    <AuthSurface
      description={en.auth.signIn.description}
      footer={
        <p>
          {en.auth.signIn.registerPrompt}{" "}
          <a className="stayza-auth-inline-link" href="/register">
            {en.auth.signIn.registerLink}
          </a>
        </p>
      }
      title={en.auth.signIn.title}
    >
      <Suspense fallback={<p>{en.auth.signIn.pending}</p>}>
        <LoginForm />
      </Suspense>
    </AuthSurface>
  );
}
