export interface RegistrationCapabilityEnvironment {
  readonly NEXT_PUBLIC_STAYZA_AUTH_PHONE_ENABLED?: string;
  readonly NODE_ENV?: string;
}

export function isPhoneRegistrationEnabled(
  environment: RegistrationCapabilityEnvironment = process.env,
): boolean {
  const configured = environment.NEXT_PUBLIC_STAYZA_AUTH_PHONE_ENABLED;
  if (configured !== undefined) return configured === "true";
  return environment.NODE_ENV !== "production";
}
