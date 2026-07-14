import { spawn, spawnSync } from "node:child_process";
import { closeSync, existsSync, openSync, rmSync } from "node:fs";
import { isAbsolute, join, relative, resolve } from "node:path";

const workingDirectory = process.cwd();
const cliPath = resolve(
  workingDirectory,
  "node_modules/@cyclonedx/cyclonedx-npm/bin/cyclonedx-npm-cli.js",
);
const cliArguments = process.argv.slice(2);
const outputIndex = cliArguments.indexOf("--output-file");

if (!existsSync(cliPath)) {
  throw new Error(
    `CycloneDX CLI is missing from the staging workspace: ${cliPath}`,
  );
}
if (outputIndex < 0 || outputIndex === cliArguments.length - 1) {
  throw new Error("CycloneDX runner requires --output-file.");
}

const requestedOutput = cliArguments[outputIndex + 1];
const outputPath = resolve(workingDirectory, requestedOutput);
const outputRelativePath = relative(workingDirectory, outputPath);
if (
  requestedOutput === "-" ||
  isAbsolute(outputRelativePath) ||
  outputRelativePath.startsWith("..")
) {
  throw new Error("CycloneDX output must remain inside the staging workspace.");
}

const diagnosticPath = join(workingDirectory, ".cyclonedx-npm.log");
const environment = { ...process.env };
delete environment.npm_execpath;

function terminateProcessTree(processId) {
  if (process.platform === "win32") {
    const systemRoot = process.env.SystemRoot ?? "C:\\Windows";
    spawnSync(
      join(systemRoot, "System32", "taskkill.exe"),
      ["/PID", String(processId), "/T", "/F"],
      { shell: false, stdio: "ignore" },
    );
    return;
  }
  try {
    process.kill(-processId, "SIGKILL");
  } catch {
    // The child may have exited between the timeout and termination.
  }
}

function runAttempt(timeoutMilliseconds) {
  return new Promise((resolveAttempt) => {
    const diagnostics = openSync(diagnosticPath, "w");
    const child = spawn(process.execPath, [cliPath, ...cliArguments], {
      cwd: workingDirectory,
      detached: process.platform !== "win32",
      env: environment,
      shell: false,
      stdio: ["ignore", "inherit", diagnostics],
    });
    let timedOut = false;
    let settled = false;
    const timeout = setTimeout(() => {
      timedOut = true;
      if (child.pid !== undefined) {
        terminateProcessTree(child.pid);
      }
    }, timeoutMilliseconds);

    const settle = (code, error) => {
      if (settled) {
        return;
      }
      settled = true;
      clearTimeout(timeout);
      closeSync(diagnostics);
      resolveAttempt({ code, error, timedOut });
    };
    child.once("error", (error) => settle(null, error));
    child.once("close", (code) => settle(code, undefined));
  });
}

rmSync(outputPath, { force: true });
const warmup = await runAttempt(15_000);
if (warmup.code === 0 && !warmup.timedOut) {
  rmSync(diagnosticPath, { force: true });
  process.exit(0);
}

if (warmup.timedOut) {
  console.warn(
    "CycloneDX cold start exceeded 15 seconds; retrying after safe termination.",
  );
}
rmSync(outputPath, { force: true });
const retry = await runAttempt(120_000);
if (retry.code !== 0 || retry.timedOut || retry.error !== undefined) {
  const reason = retry.timedOut
    ? "timed out"
    : (retry.error?.message ?? `exited with status ${retry.code}`);
  throw new Error(`CycloneDX generation ${reason}.`);
}

rmSync(diagnosticPath, { force: true });
