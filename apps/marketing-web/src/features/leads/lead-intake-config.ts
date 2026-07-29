export interface PublicLeadIntakeConfig {
  apiBaseUrl: string | null;
  contactEmail: string | null;
  enabled: boolean;
}

const EMAIL_PATTERN = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

function verifiedContactEmail(value: string | undefined) {
  const candidate = value?.trim();
  return candidate && EMAIL_PATTERN.test(candidate) ? candidate : null;
}

function verifiedApiBaseUrl(value: string | undefined) {
  const candidate = value?.trim();
  if (!candidate) {
    return null;
  }

  try {
    const url = new URL(candidate);
    const isLocalHttp =
      url.protocol === "http:" &&
      (url.hostname === "localhost" || url.hostname === "127.0.0.1");

    if (url.protocol !== "https:" && !isLocalHttp) {
      return null;
    }

    url.hash = "";
    url.search = "";
    return url.toString().replace(/\/$/, "");
  } catch {
    return null;
  }
}

export function getPublicLeadIntakeConfig(): PublicLeadIntakeConfig {
  const apiBaseUrl = verifiedApiBaseUrl(process.env.NEXT_PUBLIC_STAYZA_API_URL);
  const enabled =
    process.env.NEXT_PUBLIC_STAYZA_LEAD_INTAKE_ENABLED === "true" &&
    apiBaseUrl !== null;

  return {
    apiBaseUrl,
    contactEmail: verifiedContactEmail(
      process.env.NEXT_PUBLIC_STAYZA_CONTACT_EMAIL,
    ),
    enabled,
  };
}

export function hasPublicConversationChannel(
  config: PublicLeadIntakeConfig = getPublicLeadIntakeConfig(),
) {
  return config.enabled || config.contactEmail !== null;
}
