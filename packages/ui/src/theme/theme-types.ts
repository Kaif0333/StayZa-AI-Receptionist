export const stayZaThemes = [
  "cloud-light",
  "warm-horizon-sunset",
  "midnight-stay-dark",
] as const;

export type StayZaTheme = (typeof stayZaThemes)[number];

export const themeStorageKey = "stayza-theme";

export function isStayZaTheme(value: string | null): value is StayZaTheme {
  return stayZaThemes.some((theme) => theme === value);
}
