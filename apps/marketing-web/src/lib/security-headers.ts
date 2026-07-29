export type SecurityHeader = {
  key: string;
  value: string;
};

export type SecurityHeaderEnvironment = {
  APP_ENV?: string;
  NODE_ENV?: string;
  NEXT_PUBLIC_STAYZA_API_URL?: string;
};

const permissionsPolicy = [
  "accelerometer=()",
  "autoplay=()",
  "camera=()",
  "display-capture=()",
  "encrypted-media=()",
  "fullscreen=(self)",
  "geolocation=()",
  "gyroscope=()",
  "magnetometer=()",
  "microphone=()",
  "midi=()",
  "payment=()",
  "picture-in-picture=()",
  "publickey-credentials-get=()",
  "screen-wake-lock=()",
  "usb=()",
  "xr-spatial-tracking=()",
].join(", ");

export function isProductionDeployment(
  environment: Pick<SecurityHeaderEnvironment, "APP_ENV">,
): boolean {
  return environment.APP_ENV?.trim().toLowerCase() === "production";
}

function getHttpOrigin(candidate: string | undefined): string | undefined {
  if (!candidate || /[\r\n]/u.test(candidate)) {
    return undefined;
  }

  try {
    const url = new URL(candidate);

    if (
      !["http:", "https:"].includes(url.protocol) ||
      url.username ||
      url.password
    ) {
      return undefined;
    }

    return url.origin;
  } catch {
    return undefined;
  }
}

export function createContentSecurityPolicy(
  environment: SecurityHeaderEnvironment,
): string {
  const productionDeployment = isProductionDeployment(environment);
  const developmentRuntime = environment.NODE_ENV === "development";
  const apiOrigin =
    getHttpOrigin(environment.NEXT_PUBLIC_STAYZA_API_URL) ??
    (developmentRuntime ? "http://localhost:8000" : undefined);

  const scriptSources = ["'self'", "'unsafe-inline'"];
  if (developmentRuntime) {
    scriptSources.push("'unsafe-eval'");
  }

  const connectSources = ["'self'"];
  if (apiOrigin) {
    connectSources.push(apiOrigin);
  }
  if (developmentRuntime) {
    connectSources.push("ws:", "wss:");
  }

  const directives = [
    "default-src 'self'",
    `script-src ${scriptSources.join(" ")}`,
    "style-src 'self' 'unsafe-inline'",
    "img-src 'self' data: blob:",
    "font-src 'self' data:",
    `connect-src ${connectSources.join(" ")}`,
    "media-src 'self'",
    "manifest-src 'self'",
    "worker-src 'self' blob:",
    "object-src 'none'",
    "base-uri 'self'",
    "form-action 'self'",
    "frame-src 'none'",
    "frame-ancestors 'none'",
  ];

  if (productionDeployment) {
    directives.push("upgrade-insecure-requests");
  }

  return directives.join("; ");
}

export function createSecurityHeaders(
  environment: SecurityHeaderEnvironment,
): SecurityHeader[] {
  const headers: SecurityHeader[] = [
    {
      key: "Content-Security-Policy",
      value: createContentSecurityPolicy(environment),
    },
    { key: "X-Content-Type-Options", value: "nosniff" },
    { key: "X-Frame-Options", value: "DENY" },
    { key: "Referrer-Policy", value: "strict-origin-when-cross-origin" },
    { key: "Permissions-Policy", value: permissionsPolicy },
    { key: "X-DNS-Prefetch-Control", value: "off" },
  ];

  if (isProductionDeployment(environment)) {
    headers.push({
      key: "Strict-Transport-Security",
      value: "max-age=31536000; includeSubDomains",
    });
  }

  return headers;
}
