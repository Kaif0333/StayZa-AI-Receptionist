import { spawn, spawnSync } from "node:child_process";
import { copyFileSync, existsSync } from "node:fs";
import { delimiter, dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const SCRIPT_PATH = fileURLToPath(import.meta.url);
const ROOT = resolve(dirname(SCRIPT_PATH), "..");
const TOOLS = join(ROOT, ".tools");
const EXPECTED = Object.freeze({
  node: "24.18.0",
  pnpm: "11.13.0",
  python: "3.13.14",
  uv: "0.11.28",
});

const PLATFORM_COMMANDS = Object.freeze([
  "auth-acceptance",
  "auth-fixtures",
  "auth-keys",
  "auth-seed",
  "bootstrap",
  "dev",
  "doctor",
  "load-test",
  "migration",
  "migration-check",
  "reset",
  "security-scan",
  "stop",
  "test-e2e",
  "test-integration",
  "test-voice",
]);

class UsageError extends Error {}

function portableNodeCandidates() {
  const version = `node-v${EXPECTED.node}`;
  return process.platform === "win32"
    ? [
        join(TOOLS, "node", `${version}-win-x64`, "node.exe"),
        join(TOOLS, "node", `${version}-win-arm64`, "node.exe"),
      ]
    : [
        join(TOOLS, "node", `${version}-linux-x64`, "bin", "node"),
        join(TOOLS, "node", `${version}-linux-arm64`, "bin", "node"),
      ];
}

function firstExisting(paths) {
  return paths.find((path) => existsSync(path));
}

function toolEnvironment(portableNode) {
  const paths = [join(TOOLS, "bin"), join(TOOLS, "uv")];
  if (portableNode !== undefined) {
    paths.unshift(dirname(portableNode));
  }
  return {
    ...process.env,
    PATH: [...paths, process.env.PATH ?? ""].join(delimiter),
  };
}

const portableNode = firstExisting(portableNodeCandidates());
const environment = toolEnvironment(portableNode);

if (
  process.versions.node !== EXPECTED.node &&
  portableNode !== undefined &&
  resolve(process.execPath) !== resolve(portableNode)
) {
  const delegated = spawnSync(
    portableNode,
    [SCRIPT_PATH, ...process.argv.slice(2)],
    {
      cwd: ROOT,
      env: environment,
      shell: false,
      stdio: "inherit",
    },
  );
  if (delegated.error) {
    console.error(
      `Unable to start the pinned Node runtime: ${delegated.error.message}`,
    );
    process.exit(1);
  }
  process.exit(delegated.status ?? 1);
}

process.chdir(ROOT);

function uvExecutable() {
  const local = join(
    TOOLS,
    "uv",
    process.platform === "win32" ? "uv.exe" : "uv",
  );
  return existsSync(local) ? local : "uv";
}

const uv = uvExecutable();
const corepackPnpm = join(
  dirname(process.execPath),
  "node_modules",
  "corepack",
  "dist",
  "pnpm.js",
);

function run(command, args, options = {}) {
  const capture = options.capture === true;
  const result = spawnSync(command, args, {
    cwd: ROOT,
    encoding: capture ? "utf8" : undefined,
    env: environment,
    shell: false,
    stdio: capture ? "pipe" : "inherit",
  });
  if (result.error) {
    throw new Error(`Unable to run ${command}: ${result.error.message}`);
  }
  if (result.status !== 0) {
    const details = capture
      ? (result.stderr || result.stdout || "").trim()
      : "";
    throw new Error(
      `${command} exited with status ${result.status}${details ? `: ${details}` : ""}`,
    );
  }
  return result;
}

function output(command, args) {
  return run(command, args, { capture: true }).stdout.trim();
}

function runPnpm(args, options = {}) {
  if (process.platform !== "win32") {
    return run("pnpm", args, options);
  }
  if (!existsSync(corepackPnpm)) {
    throw new Error(`Corepack pnpm entrypoint is missing: ${corepackPnpm}`);
  }
  return run(process.execPath, [corepackPnpm, ...args], options);
}

function pnpmOutput(args) {
  return runPnpm(args, { capture: true }).stdout.trim();
}

function assertVersion(name, actual, expected) {
  if (actual !== expected) {
    throw new Error(
      `${name} ${expected} is required; found ${actual || "unknown"}`,
    );
  }
}

function readPythonVersion() {
  const python = output(uv, ["python", "find", EXPECTED.python]);
  return output(python, [
    "-c",
    "import platform; print(platform.python_version())",
  ]);
}

function verifyDoctor(emit = true) {
  run("docker", ["info", "--format", "{{.ServerVersion}}"], { capture: true });
  const uvVersion = output(uv, ["--version"]).match(/^uv\s+(\S+)/)?.[1] ?? "";
  const report = {
    docker: "available",
    node: process.versions.node,
    python: readPythonVersion(),
    pnpm: pnpmOutput(["--version"]),
    uv: uvVersion,
  };
  for (const name of ["node", "python", "pnpm", "uv"]) {
    assertVersion(name, report[name], EXPECTED[name]);
  }
  if (emit) {
    console.log(JSON.stringify(report));
  }
  return report;
}

function initializeObjectStorage() {
  run("docker", ["compose", "run", "--rm", "minio-init"]);
}

function startDependencies() {
  run("docker", ["compose", "up", "-d", "--wait"]);
  initializeObjectStorage();
}

function bootstrapDatabaseRole() {
  run("docker", [
    "compose",
    "exec",
    "-T",
    "postgres",
    "psql",
    "-U",
    "stayza_local",
    "-d",
    "stayza_local",
    "-f",
    "/docker-entrypoint-initdb.d/20-stayza-app-role.sql",
  ]);
}

function migrateAndSeed() {
  bootstrapDatabaseRole();
  run(uv, ["run", "alembic", "upgrade", "head"]);
  run(uv, ["run", "python", "services/backend/scripts/seed_local.py"]);
  createLocalAuthFixtures();
}

function createLocalAuthFixtures() {
  run(uv, [
    "run",
    "python",
    "services/backend/scripts/create_local_auth_fixtures.py",
  ]);
}

function seedLocalAuthentication() {
  run(uv, [
    "run",
    "python",
    "services/backend/scripts/assert_local_auth_tooling_targets.py",
  ]);
  ensureLocalAuthKeys();
  startDependencies();
  migrateAndSeed();
}

function ensureLocalAuthKeys() {
  run(uv, [
    "run",
    "python",
    "services/backend/scripts/generate_local_auth_keys.py",
  ]);
}

function bootstrap() {
  verifyDoctor(false);
  if (!existsSync(join(ROOT, ".env"))) {
    copyFileSync(join(ROOT, ".env.example"), join(ROOT, ".env"));
    console.log("Created .env from .env.example");
  }
  runPnpm(["install", "--frozen-lockfile"]);
  run(uv, ["sync", "--frozen", "--all-groups"]);
  ensureLocalAuthKeys();
  startDependencies();
  migrateAndSeed();
  console.log("StayZa local dependencies and synthetic data are ready.");
  console.log("Run pnpm dev, then open:");
  console.log("  Marketing: http://localhost:3000");
  console.log("  Hotel:     http://localhost:3001");
  console.log("  Admin:     http://localhost:3002");
  console.log("  API:       http://localhost:8000");
  console.log("  MinIO:     http://localhost:9001");
}

function dev() {
  ensureLocalAuthKeys();
  startDependencies();
  runPnpm([
    "exec",
    "concurrently",
    "--kill-others-on-fail",
    "--names",
    "api,web",
    "uv run uvicorn stayza.main:app --app-dir services/backend/src --host 0.0.0.0 --port 8000 --reload",
    "pnpm turbo run dev",
  ]);
}

function reset(args) {
  if (!args.includes("--confirm-local-reset")) {
    throw new UsageError(
      "Reset requires --confirm-local-reset because it deletes local Compose volumes.",
    );
  }
  run("docker", ["compose", "down", "-v"]);
  bootstrap();
}

function integrationTest() {
  ensureLocalAuthKeys();
  startDependencies();
  migrateAndSeed();
  const api = spawn(
    uv,
    [
      "run",
      "uvicorn",
      "stayza.main:app",
      "--app-dir",
      "services/backend/src",
      "--host",
      "127.0.0.1",
      "--port",
      "8000",
    ],
    {
      cwd: ROOT,
      detached: process.platform !== "win32",
      env: environment,
      shell: false,
      stdio: "inherit",
    },
  );
  try {
    const readinessProbe = [
      "import sys, time, httpx",
      "for attempt in range(60):",
      "    try:",
      "        if httpx.get('http://127.0.0.1:8000/health/live', timeout=1).status_code == 200:",
      "            sys.exit(0)",
      "    except httpx.HTTPError:",
      "        pass",
      "    time.sleep(0.25)",
      "sys.exit(1)",
    ].join("\n");
    run(uv, ["run", "python", "-c", readinessProbe]);
    run(uv, ["run", "pytest", "-m", "integration"]);
  } finally {
    stopProcessTree(api.pid);
  }
}

function migrationCheck() {
  run(uv, [
    "run",
    "python",
    "services/backend/scripts/assert_local_migration_target.py",
  ]);
  ensureLocalAuthKeys();
  startDependencies();
  bootstrapDatabaseRole();
  run(uv, ["run", "alembic", "upgrade", "head"]);
  run(uv, [
    "run",
    "pytest",
    "services/backend/tests/integration/test_migration_lifecycle.py",
  ]);
}

function authAcceptance() {
  seedLocalAuthentication();
  run(uv, [
    "run",
    "python",
    "services/backend/scripts/clear_local_auth_state.py",
  ]);
  const api = spawn(
    uv,
    [
      "run",
      "uvicorn",
      "stayza.main:app",
      "--app-dir",
      "services/backend/src",
      "--host",
      "127.0.0.1",
      "--port",
      "8000",
    ],
    {
      cwd: ROOT,
      detached: process.platform !== "win32",
      env: environment,
      shell: false,
      stdio: "inherit",
    },
  );
  try {
    const readinessProbe = [
      "import sys, time, httpx",
      "for attempt in range(60):",
      "    try:",
      "        if httpx.get('http://127.0.0.1:8000/health/live', timeout=1).status_code == 200:",
      "            sys.exit(0)",
      "    except httpx.HTTPError:",
      "        pass",
      "    time.sleep(0.25)",
      "sys.exit(1)",
    ].join("\n");
    run(uv, ["run", "python", "-c", readinessProbe]);
    run(uv, ["run", "python", "tests/load/auth_boundaries.py"]);
  } finally {
    stopProcessTree(api.pid);
  }
}

function stopProcessTree(processId) {
  if (processId === undefined) {
    return;
  }
  if (process.platform === "win32") {
    const systemRoot = process.env.SystemRoot ?? "C:\\Windows";
    spawnSync(
      join(systemRoot, "System32", "taskkill.exe"),
      ["/PID", String(processId), "/T", "/F"],
      {
        cwd: ROOT,
        env: environment,
        shell: false,
        stdio: "ignore",
      },
    );
    return;
  }
  try {
    process.kill(-processId, "SIGTERM");
  } catch {
    // The process may already have exited after a startup failure.
  }
}

function endToEndTest() {
  startDependencies();
  migrateAndSeed();
  runPnpm(["exec", "playwright", "test"]);
}

function voiceTest() {
  console.log("Milestone 0: no voice runtime; simulator contract only");
  run(uv, [
    "run",
    "pytest",
    "services/backend/tests/unit/test_provider_simulator.py",
  ]);
}

function createMigration(args) {
  const name = args
    .filter((arg) => arg !== "--")
    .join(" ")
    .trim();
  if (!name) {
    throw new UsageError("Migration requires a non-empty name.");
  }
  run(uv, ["run", "alembic", "revision", "--autogenerate", "-m", name]);
}

function securityScan() {
  run(uv, ["run", "python", "scripts/security/scan-secrets.py"]);
  run(process.execPath, ["scripts/security/audit-javascript.mjs", "high"]);
  run(uv, ["run", "pip-audit"]);
  if (process.platform === "win32") {
    const systemRoot = process.env.SystemRoot ?? "C:\\Windows";
    const powershell = join(
      systemRoot,
      "System32",
      "WindowsPowerShell",
      "v1.0",
      "powershell.exe",
    );
    run(powershell, [
      "-NoProfile",
      "-ExecutionPolicy",
      "Bypass",
      "-File",
      "scripts/security/generate-sbom.ps1",
    ]);
  } else {
    run("sh", ["scripts/security/generate-sbom.sh"]);
  }
}

function loadTest() {
  run(uv, ["run", "python", "tests/load/health_smoke.py"]);
}

function supportedCommands() {
  return `Supported commands: ${PLATFORM_COMMANDS.join(", ")}`;
}

const [command, ...args] = process.argv.slice(2);

try {
  switch (command) {
    case "auth-acceptance":
      authAcceptance();
      break;
    case "auth-fixtures":
      createLocalAuthFixtures();
      break;
    case "auth-keys":
      ensureLocalAuthKeys();
      break;
    case "auth-seed":
      seedLocalAuthentication();
      break;
    case "bootstrap":
      bootstrap();
      break;
    case "dev":
      dev();
      break;
    case "doctor":
      verifyDoctor();
      break;
    case "load-test":
      loadTest();
      break;
    case "migration":
      createMigration(args);
      break;
    case "migration-check":
      migrationCheck();
      break;
    case "reset":
      reset(args);
      break;
    case "security-scan":
      securityScan();
      break;
    case "stop":
      run("docker", ["compose", "down"]);
      break;
    case "test-e2e":
      endToEndTest();
      break;
    case "test-integration":
      integrationTest();
      break;
    case "test-voice":
      voiceTest();
      break;
    default:
      throw new UsageError(`Unknown platform command: ${command ?? "(none)"}`);
  }
} catch (error) {
  console.error(error instanceof Error ? error.message : String(error));
  if (error instanceof UsageError) {
    console.error(supportedCommands());
    process.exit(2);
  }
  process.exit(1);
}
