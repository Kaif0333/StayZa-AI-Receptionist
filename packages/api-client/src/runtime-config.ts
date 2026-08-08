export interface StayZaApiRuntimeEnvironment {
  readonly NODE_ENV?: string;
  readonly NEXT_PUBLIC_STAYZA_API_URL?: string;
}

function isDevelopmentOrTest(
  environment: StayZaApiRuntimeEnvironment,
): boolean {
  const nodeEnvironment = environment.NODE_ENV?.trim().toLowerCase();
  return nodeEnvironment === "development" || nodeEnvironment === "test";
}

export function isUnsafeLocalHostname(hostname: string): boolean {
  const normalizedHostname = hostname
    .trim()
    .toLowerCase()
    .replace(/^\[|\]$/gu, "")
    .replace(/\.$/u, "");
  const mappedAddress = normalizedHostname.match(
    /^(?:::ffff:|0:0:0:0:0:ffff:)([0-9a-f:.]+)$/u,
  )?.[1];
  const mappedDottedOctet = mappedAddress?.split(".")[0];
  const mappedHexGroup = mappedAddress?.split(":")[0];
  const mappedLoopbackOrUnspecified =
    mappedDottedOctet === "0" ||
    mappedDottedOctet === "127" ||
    (mappedAddress?.includes(":") === true &&
      mappedHexGroup !== undefined &&
      [0, 127].includes((Number.parseInt(mappedHexGroup, 16) >>> 8) & 0xff));
  return (
    normalizedHostname === "localhost" ||
    normalizedHostname.endsWith(".localhost") ||
    normalizedHostname === "::1" ||
    normalizedHostname === "::" ||
    normalizedHostname === "0:0:0:0:0:0:0:1" ||
    normalizedHostname === "0:0:0:0:0:0:0:0" ||
    normalizedHostname === "0.0.0.0" ||
    normalizedHostname.startsWith("127.") ||
    mappedLoopbackOrUnspecified
  );
}

export function resolveStayZaApiBaseUrl(
  environment: StayZaApiRuntimeEnvironment,
  localDefault = "http://localhost:8000",
): string {
  const localRuntime = isDevelopmentOrTest(environment);
  const candidate =
    environment.NEXT_PUBLIC_STAYZA_API_URL?.trim() ||
    (localRuntime ? localDefault : "");
  const requirement = localRuntime
    ? "an absolute HTTPS origin or an HTTP loopback origin"
    : "an absolute, non-loopback HTTPS origin";
  const failure = () =>
    new Error(
      `StayZa API is unavailable: NEXT_PUBLIC_STAYZA_API_URL must be ${requirement} without credentials, a path, query parameters, or a fragment.`,
    );

  if (!candidate || /[\r\n]/u.test(candidate)) throw failure();

  let url: URL;
  try {
    url = new URL(candidate);
  } catch {
    throw failure();
  }

  const loopback = isUnsafeLocalHostname(url.hostname);
  const permittedProtocol = localRuntime
    ? url.protocol === "https:" || (url.protocol === "http:" && loopback)
    : url.protocol === "https:" && !loopback;
  const exactOrigin =
    url.pathname === "/" && url.search === "" && url.hash === "";

  if (
    !permittedProtocol ||
    url.username !== "" ||
    url.password !== "" ||
    !exactOrigin
  ) {
    throw failure();
  }

  return url.origin;
}
