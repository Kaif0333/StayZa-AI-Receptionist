import { readFileSync } from "node:fs";
import { gunzipSync } from "node:zlib";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const SCRIPT_PATH = fileURLToPath(import.meta.url);
const ROOT = resolve(dirname(SCRIPT_PATH), "..", "..");
const SEVERITY_RANK = Object.freeze({
  info: 0,
  low: 1,
  moderate: 2,
  high: 3,
  critical: 4,
});

function createAuditPayload(lockfile) {
  const packages = new Map();
  const lines = lockfile.split(/\r?\n/);
  const packagesStart = lines.indexOf("packages:");
  const snapshotsStart = lines.indexOf("snapshots:");
  if (
    packagesStart < 0 ||
    snapshotsStart < 0 ||
    snapshotsStart <= packagesStart
  ) {
    throw new TypeError(
      "pnpm lockfile is missing package or snapshot sections",
    );
  }
  for (const line of lines.slice(packagesStart + 1, snapshotsStart)) {
    const match = /^  (\S.*):$/.exec(line);
    if (match === null) {
      continue;
    }
    const locator = match[1].replace(/^'|'$/g, "");
    const separator = locator.lastIndexOf("@");
    if (separator <= 0 || separator === locator.length - 1) {
      throw new TypeError(`Unsupported pnpm package locator: ${locator}`);
    }
    const name = locator.slice(0, separator);
    const version = locator.slice(separator + 1);
    const versions = packages.get(name) ?? new Set();
    versions.add(version);
    packages.set(name, versions);
  }
  return Object.fromEntries(
    [...packages.entries()]
      .sort(([left], [right]) => left.localeCompare(right))
      .map(([name, versions]) => [name, [...versions].sort()]),
  );
}

function auditEndpoint() {
  const configured =
    process.env.npm_config_registry ??
    process.env.NPM_CONFIG_REGISTRY ??
    "https://registry.npmjs.org";
  const registry = new URL(configured);
  if (!["http:", "https:"].includes(registry.protocol)) {
    throw new TypeError("npm registry must use HTTP or HTTPS");
  }
  return new URL(
    "-/npm/v1/security/advisories/bulk",
    `${registry.href.replace(/\/?$/, "/")}`,
  );
}

function decodeAuditResponse(bytes) {
  const body =
    bytes.length >= 2 && bytes[0] === 0x1f && bytes[1] === 0x8b
      ? gunzipSync(bytes)
      : bytes;
  const parsed = JSON.parse(body.toString("utf8"));
  if (parsed === null || Array.isArray(parsed) || typeof parsed !== "object") {
    throw new TypeError("npm audit response must be an advisory object");
  }
  return parsed;
}

async function requestAdvisories(payload) {
  const response = await fetch(auditEndpoint(), {
    method: "POST",
    headers: {
      accept: "application/json",
      "accept-encoding": "identity",
      "content-type": "application/json",
    },
    body: JSON.stringify(payload),
    signal: AbortSignal.timeout(30_000),
  });
  if (!response.ok) {
    throw new Error(`npm audit endpoint returned HTTP ${response.status}`);
  }
  return decodeAuditResponse(Buffer.from(await response.arrayBuffer()));
}

function flattenAdvisories(advisories) {
  const findings = [];
  for (const [packageName, entries] of Object.entries(advisories)) {
    if (!Array.isArray(entries)) {
      throw new TypeError(
        `npm audit entries for ${packageName} must be an array`,
      );
    }
    for (const entry of entries) {
      if (
        entry === null ||
        typeof entry !== "object" ||
        !(entry.severity in SEVERITY_RANK)
      ) {
        throw new TypeError(`npm audit entry for ${packageName} is malformed`);
      }
      findings.push({
        packageName,
        severity: entry.severity,
        title:
          typeof entry.title === "string" ? entry.title : "Untitled advisory",
        url: typeof entry.url === "string" ? entry.url : "",
      });
    }
  }
  return findings.sort(
    (left, right) =>
      SEVERITY_RANK[right.severity] - SEVERITY_RANK[left.severity] ||
      left.packageName.localeCompare(right.packageName),
  );
}

async function main() {
  const auditLevel = process.argv[2] ?? "high";
  if (!(auditLevel in SEVERITY_RANK)) {
    throw new TypeError(`Unsupported audit level: ${auditLevel}`);
  }
  const payload = createAuditPayload(
    readFileSync(join(ROOT, "pnpm-lock.yaml"), "utf8"),
  );
  const lockedVersionCount = Object.values(payload).reduce(
    (total, versions) => total + versions.length,
    0,
  );
  const findings = flattenAdvisories(await requestAdvisories(payload));
  console.log(
    `JavaScript advisory audit checked ${Object.keys(payload).length} package names ` +
      `and ${lockedVersionCount} locked versions.`,
  );
  for (const finding of findings) {
    console.log(
      `${finding.severity}: ${finding.packageName}: ${finding.title}` +
        `${finding.url ? ` (${finding.url})` : ""}`,
    );
  }
  const blocking = findings.filter(
    (finding) => SEVERITY_RANK[finding.severity] >= SEVERITY_RANK[auditLevel],
  );
  if (blocking.length > 0) {
    throw new Error(
      `JavaScript advisory audit failed with ${blocking.length} ${auditLevel}-or-higher finding(s).`,
    );
  }
  console.log(
    findings.length === 0
      ? "No known JavaScript dependency vulnerabilities found."
      : `No ${auditLevel}-or-higher JavaScript dependency vulnerabilities found.`,
  );
}

try {
  await main();
} catch (error) {
  console.error(
    `JavaScript advisory audit failed closed: ${
      error instanceof Error ? error.message : String(error)
    }`,
  );
  process.exitCode = 1;
}
