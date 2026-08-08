from __future__ import annotations

import json
import pathlib
import tomllib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]


class MilestoneOneContractTest(unittest.TestCase):
    def test_authentication_architecture_is_approved(self) -> None:
        plan = (
            ROOT
            / "docs"
            / "implementation"
            / "plans"
            / "MILESTONE_01_AUTHENTICATION_TENANCY_AND_RBAC_IMPLEMENTATION_PLAN.md"
        ).read_text(encoding="utf-8")
        adr = (ROOT / "docs" / "11-adrs" / "ADR-0011-auth-session-and-rls-boundaries.md").read_text(
            encoding="utf-8"
        )
        decision_log = (ROOT / "docs" / "00-governance" / "DECISION_LOG.md").read_text(
            encoding="utf-8"
        )

        self.assertIn("**Status:** Approved for implementation", plan)
        self.assertIn("- Decision: Approved for implementation", plan)
        self.assertIn("## Status\n\nAccepted", adr)
        self.assertIn("- Decision: Accepted for Milestone 1 implementation", adr)
        self.assertIn("| 0011 | Authentication session and RLS boundaries |", decision_log)
        self.assertNotIn("0011 | Authentication session and RLS boundaries (Proposed", decision_log)

    def test_authentication_dependencies_are_exact_and_locked(self) -> None:
        expected_direct_dependencies = {
            "cryptography==50.0.0": ("cryptography", "50.0.0"),
            "email-validator==2.3.0": ("email-validator", "2.3.0"),
            "pwdlib[argon2]==0.3.0": ("pwdlib", "0.3.0"),
            "PyJWT[crypto]==2.13.0": ("pyjwt", "2.13.0"),
            "pyotp==2.10.0": ("pyotp", "2.10.0"),
        }

        pyproject = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
        direct_dependencies = set(pyproject["project"]["dependencies"])
        lock = tomllib.loads((ROOT / "uv.lock").read_text(encoding="utf-8"))
        locked_versions = {
            package["name"].lower(): package["version"] for package in lock["package"]
        }

        for requirement, (package_name, version) in expected_direct_dependencies.items():
            with self.subTest(requirement=requirement):
                self.assertIn(requirement, direct_dependencies)
                self.assertEqual(locked_versions.get(package_name), version)

    def test_authentication_dependencies_are_in_license_register(self) -> None:
        license_register = (
            ROOT / "docs" / "07-engineering" / "THIRD_PARTY_LICENSE_REGISTER.md"
        ).read_text(encoding="utf-8")

        for dependency in (
            "cryptography 50.0.0",
            "email-validator 2.3.0",
            "pwdlib 0.3.0",
            "PyJWT 2.13.0",
            "pyotp 2.10.0",
        ):
            with self.subTest(dependency=dependency):
                self.assertIn(f"| {dependency} |", license_register)

    def test_database_owner_and_runtime_role_are_separated(self) -> None:
        environment = (ROOT / ".env.example").read_text(encoding="utf-8")
        configuration = (ROOT / "services" / "backend" / "src" / "stayza" / "config.py").read_text(
            encoding="utf-8"
        )
        alembic_environment = (ROOT / "services" / "backend" / "alembic" / "env.py").read_text(
            encoding="utf-8"
        )
        platform = (ROOT / "scripts" / "platform.mjs").read_text(encoding="utf-8")
        bootstrap_role = ROOT / "scripts" / "postgres" / "bootstrap-local-app-role.sql"

        self.assertIn("MIGRATION_DATABASE_URL=postgresql+asyncpg://stayza_local:", environment)
        self.assertIn("DATABASE_URL=postgresql+asyncpg://stayza_app:", environment)
        self.assertIn("class MigrationSettings(BaseSettings):", configuration)
        self.assertIn("def get_migration_settings() -> MigrationSettings:", configuration)
        self.assertIn("get_migration_settings().migration_database_url", alembic_environment)
        self.assertNotIn("get_settings", alembic_environment)
        self.assertTrue(bootstrap_role.is_file())
        role_sql = bootstrap_role.read_text(encoding="utf-8")
        for contract in (
            "NOSUPERUSER",
            "NOCREATEDB",
            "NOCREATEROLE",
            "NOINHERIT",
            "NOREPLICATION",
            "NOBYPASSRLS",
        ):
            with self.subTest(contract=contract):
                self.assertIn(contract, role_sql)
        self.assertIn("REVOKE TEMPORARY ON DATABASE", role_sql)
        self.assertIn("bootstrapDatabaseRole", platform)

    def test_auth_tenancy_migration_forces_rls_on_every_tenant_table(self) -> None:
        migration_path = (
            ROOT / "services" / "backend" / "alembic" / "versions" / "0002_auth_tenancy_rbac.py"
        )
        self.assertTrue(migration_path.is_file())
        migration = migration_path.read_text(encoding="utf-8")

        tenant_tables = (
            "organizations",
            "properties",
            "memberships",
            "membership_roles",
            "membership_invitations",
            "support_access_grants",
            "support_grant_permissions",
            "audit_events",
        )
        for table in tenant_tables:
            with self.subTest(table=table):
                self.assertIn(f'"{table}",', migration)

        self.assertIn('_set_rls("ENABLE ROW LEVEL SECURITY", table=table)', migration)
        self.assertIn('_set_rls("FORCE ROW LEVEL SECURITY", table=table)', migration)
        self.assertIn("append_audit_event", migration)
        self.assertIn('RUNTIME_ROLE = "stayza_app"', migration)
        self.assertIn("GRANT SELECT", migration)
        self.assertNotIn("BYPASSRLS TO", migration)

    def test_schema_models_and_reviewable_dbml_exist(self) -> None:
        required_files = (
            "services/backend/src/stayza/infrastructure/models.py",
            "services/backend/src/stayza/models.py",
            "services/backend/src/stayza/auth/models.py",
            "services/backend/src/stayza/tenancy/models.py",
            "services/backend/src/stayza/properties/models.py",
            "services/backend/src/stayza/support/models.py",
            "services/backend/src/stayza/audit/models.py",
            "services/backend/src/stayza/infrastructure/tenant_context.py",
            "docs/implementation/evidence/milestone-01/auth-tenancy.dbml",
        )
        for relative_path in required_files:
            with self.subTest(path=relative_path):
                self.assertTrue((ROOT / relative_path).is_file())

    def test_api_security_foundation_and_error_catalog_exist(self) -> None:
        required_files = (
            "services/backend/src/stayza/api/router.py",
            "services/backend/src/stayza/api/dependencies.py",
            "services/backend/src/stayza/common/errors.py",
            "services/backend/src/stayza/common/request_context.py",
            "services/backend/src/stayza/common/security_headers.py",
            "services/backend/src/stayza/auth/csrf.py",
        )
        for relative_path in required_files:
            with self.subTest(path=relative_path):
                self.assertTrue((ROOT / relative_path).is_file())

        machine_catalog = (ROOT / "machine" / "api-error-catalog.yaml").read_text(encoding="utf-8")
        human_catalog = (ROOT / "docs" / "03-architecture" / "API_ERROR_CATALOG.md").read_text(
            encoding="utf-8"
        )
        for error_code in (
            "AUTHENTICATION_REQUIRED",
            "AUTH_VERIFICATION_INVALID",
            "CSRF_INVALID",
            "METHOD_NOT_ALLOWED",
            "INTERNAL_ERROR",
        ):
            with self.subTest(error_code=error_code):
                self.assertIn(error_code, machine_catalog)
                self.assertIn(error_code, human_catalog)

    def test_registration_and_verification_modules_exist(self) -> None:
        required_files = (
            "services/backend/src/stayza/auth/identifiers.py",
            "services/backend/src/stayza/auth/notifier.py",
            "services/backend/src/stayza/auth/passwords.py",
            "services/backend/src/stayza/auth/repository.py",
            "services/backend/src/stayza/auth/router.py",
            "services/backend/src/stayza/auth/schemas.py",
            "services/backend/src/stayza/auth/service.py",
            "services/backend/src/stayza/auth/tokens.py",
            "services/backend/tests/unit/test_auth_registration.py",
            "services/backend/tests/integration/test_auth_registration_integration.py",
        )
        for relative_path in required_files:
            with self.subTest(path=relative_path):
                self.assertTrue((ROOT / relative_path).is_file())

    def test_session_and_recovery_modules_exist(self) -> None:
        required_files = (
            "services/backend/src/stayza/auth/cookies.py",
            "services/backend/src/stayza/auth/jwt.py",
            "services/backend/src/stayza/auth/rate_limit.py",
            "services/backend/src/stayza/auth/sessions.py",
            "services/backend/scripts/generate_local_auth_keys.py",
            "services/backend/tests/unit/test_auth_sessions.py",
            "services/backend/tests/integration/test_auth_sessions_integration.py",
        )
        for relative_path in required_files:
            with self.subTest(path=relative_path):
                self.assertTrue((ROOT / relative_path).is_file())

    def test_tenancy_property_and_permission_modules_match_machine_catalog(self) -> None:
        required_files = (
            "services/backend/alembic/versions/0004_tenancy_runtime_boundary.py",
            "services/backend/src/stayza/tenancy/permissions.py",
            "services/backend/src/stayza/tenancy/repository.py",
            "services/backend/src/stayza/tenancy/router.py",
            "services/backend/src/stayza/tenancy/schemas.py",
            "services/backend/src/stayza/tenancy/service.py",
            "services/backend/src/stayza/properties/repository.py",
            "services/backend/src/stayza/properties/router.py",
            "services/backend/src/stayza/properties/schemas.py",
            "services/backend/src/stayza/properties/service.py",
            "services/backend/tests/unit/test_tenancy_permissions.py",
            "services/backend/tests/integration/test_tenancy_permission_catalog.py",
            "services/backend/tests/integration/test_tenancy_rbac_integration.py",
        )
        for relative_path in required_files:
            with self.subTest(path=relative_path):
                self.assertTrue((ROOT / relative_path).is_file())

        catalog = (ROOT / "machine" / "roles-permissions.yaml").read_text(encoding="utf-8")
        for permission in (
            "organization.view",
            "organization.edit",
            "property.view",
            "property.create",
            "property.edit",
            "team.view",
            "team.invite",
            "team.assign_roles",
            "team.suspend",
            "session.view_own",
            "session.revoke_own",
            "session.manage_organization",
            "audit.view",
            "support.grant_access",
            "support.revoke_access",
            "platform.user_admin",
            "platform.security_audit",
            "platform.support_access",
        ):
            with self.subTest(permission=permission):
                self.assertIn(f"  {permission}:", catalog)
        for role in (
            "ORG_OWNER",
            "PROPERTY_MANAGER",
            "FRONT_DESK_AGENT",
            "STAYZA_SUPPORT",
            "STAYZA_ADMIN",
        ):
            with self.subTest(role=role):
                self.assertIn(f"  {role}:", catalog)
        self.assertIn("authorization_uses_permission_strings: true", catalog)
        self.assertIn("client_tenant_ids_are_not_authority: true", catalog)

    def test_support_grant_and_audit_boundary_modules_exist(self) -> None:
        required_files = (
            "services/backend/alembic/versions/0005_support_audit_boundary.py",
            "services/backend/src/stayza/support/policy.py",
            "services/backend/src/stayza/support/repository.py",
            "services/backend/src/stayza/support/router.py",
            "services/backend/src/stayza/support/schemas.py",
            "services/backend/src/stayza/support/service.py",
            "services/backend/src/stayza/audit/redaction.py",
            "services/backend/src/stayza/audit/repository.py",
            "services/backend/src/stayza/audit/router.py",
            "services/backend/src/stayza/audit/schemas.py",
            "services/backend/src/stayza/audit/service.py",
            "services/backend/tests/integration/test_support_audit_integration.py",
        )
        for relative_path in required_files:
            with self.subTest(path=relative_path):
                self.assertTrue((ROOT / relative_path).is_file())

        machine_catalog = (ROOT / "machine" / "api-error-catalog.yaml").read_text(encoding="utf-8")
        for code in ("SUPPORT_GRANT_REQUIRED", "SUPPORT_GRANT_EXPIRED"):
            with self.subTest(code=code):
                self.assertIn(f"code: {code}", machine_catalog)

    def test_openapi_and_typed_client_contract_files_exist(self) -> None:
        required_files = (
            "docs/api/openapi.json",
            "packages/api-client/package.json",
            "packages/api-client/src/client.ts",
            "packages/api-client/src/contracts.generated.ts",
            "packages/api-client/src/index.ts",
            "packages/api-client/tests/client.test.ts",
            "scripts/export_openapi.py",
            "scripts/generate_api_client.py",
            "services/backend/src/stayza/api/openapi_contract.py",
            "services/backend/tests/unit/test_openapi_contract.py",
        )
        for relative_path in required_files:
            with self.subTest(path=relative_path):
                self.assertTrue((ROOT / relative_path).is_file())

        package = json.loads((ROOT / "package.json").read_text(encoding="utf-8"))
        self.assertIn("openapi:generate", package["scripts"])
        self.assertIn("openapi:check", package["scripts"])

    def test_accessible_authentication_surface_files_exist(self) -> None:
        required_files = (
            "packages/ui/src/auth/auth-layout.tsx",
            "packages/ui/src/forms/form-feedback.tsx",
            "packages/ui/src/forms/password-field.tsx",
            "packages/ui/src/forms/text-field.tsx",
            "packages/ui/src/shell/protected-shell.tsx",
            "packages/ui/src/states/foundation-state.tsx",
            "packages/ui/tests/auth-foundation.test.tsx",
            "apps/marketing-web/src/app/(auth)/login/page.tsx",
            "apps/marketing-web/src/app/(auth)/register/page.tsx",
            "apps/marketing-web/src/app/(auth)/forgot-password/page.tsx",
            "apps/marketing-web/src/app/(auth)/reset-password/page.tsx",
            "apps/marketing-web/src/app/(auth)/verify/page.tsx",
            "apps/hotel-web/src/app/(protected)/overview/page.tsx",
            "apps/hotel-web/src/app/(protected)/account/page.tsx",
            "apps/hotel-web/src/app/(protected)/sessions/page.tsx",
            "apps/hotel-web/src/app/(protected)/properties/page.tsx",
            "apps/hotel-web/src/app/(protected)/team/page.tsx",
            "apps/hotel-web/src/proxy.ts",
            "apps/admin-web/src/app/(auth)/login/page.tsx",
            "apps/admin-web/src/app/(auth)/mfa/page.tsx",
            "apps/admin-web/src/app/(protected)/status/page.tsx",
            "apps/admin-web/src/proxy.ts",
            "tests/e2e/auth-tenancy.spec.ts",
        )
        for relative_path in required_files:
            with self.subTest(path=relative_path):
                self.assertTrue((ROOT / relative_path).is_file())


if __name__ == "__main__":
    unittest.main()
