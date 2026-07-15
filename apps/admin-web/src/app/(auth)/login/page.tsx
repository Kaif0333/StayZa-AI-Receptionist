import { en } from "@stayza/i18n";

import { AdminAuthSurface } from "../../../features/auth/admin-auth-surface";
import { AdminLoginForm } from "../../../features/auth/admin-login-form";

export default function AdminLoginPage() {
  return (
    <AdminAuthSurface
      description={en.adminAuth.login.description}
      title={en.adminAuth.login.title}
    >
      <AdminLoginForm />
    </AdminAuthSurface>
  );
}
