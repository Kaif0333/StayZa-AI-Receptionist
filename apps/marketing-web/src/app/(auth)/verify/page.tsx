import { Suspense } from "react";

import { en } from "@stayza/i18n";

import { AuthSurface } from "../../../features/auth/auth-surface";
import { VerifyAccount } from "../../../features/auth/verify-account";

export default function VerifyPage() {
  return (
    <AuthSurface
      description={en.auth.verify.description}
      title={en.auth.verify.title}
    >
      <Suspense fallback={<p>{en.auth.verify.pending}</p>}>
        <VerifyAccount />
      </Suspense>
    </AuthSurface>
  );
}
