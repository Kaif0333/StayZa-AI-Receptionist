import { Suspense } from "react";

import { en } from "@stayza/i18n";

import { AdminAuthSurface } from "../../../features/auth/admin-auth-surface";
import { AdminMfaForm } from "../../../features/auth/admin-mfa-form";

export default function AdminMfaPage() {
  return (
    <AdminAuthSurface
      description={en.adminAuth.mfa.description}
      title={en.adminAuth.mfa.title}
    >
      <Suspense fallback={<p>{en.adminAuth.mfa.pending}</p>}>
        <AdminMfaForm />
      </Suspense>
    </AdminAuthSurface>
  );
}
