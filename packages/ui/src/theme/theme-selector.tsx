"use client";

import * as ToggleGroup from "@radix-ui/react-toggle-group";
import { CloudSun, Moon, Sun, type LucideIcon } from "lucide-react";

import { useStayZaTheme } from "./theme-provider";
import { isStayZaTheme, type StayZaTheme } from "./theme-types";

interface ThemeOption {
  theme: StayZaTheme;
  label: "Light" | "Sunset" | "Dark";
  Icon: LucideIcon;
}

const themeOptions: ThemeOption[] = [
  { theme: "cloud-light", label: "Light", Icon: Sun },
  { theme: "warm-horizon-sunset", label: "Sunset", Icon: CloudSun },
  { theme: "midnight-stay-dark", label: "Dark", Icon: Moon },
];

export function ThemeSelector() {
  const { theme, setTheme } = useStayZaTheme();

  return (
    <div className="stayza-theme-control">
      <span className="stayza-theme-label">Appearance</span>
      <ToggleGroup.Root
        aria-label="Appearance"
        className="stayza-theme-selector"
        onValueChange={(value) => {
          if (isStayZaTheme(value)) {
            setTheme(value);
          }
        }}
        type="single"
        value={theme}
      >
        {themeOptions.map(({ theme: optionTheme, label, Icon }) => (
          <ToggleGroup.Item
            aria-label={label}
            className="stayza-theme-option"
            key={optionTheme}
            value={optionTheme}
          >
            <Icon
              aria-hidden="true"
              focusable="false"
              size={18}
              strokeWidth={2}
            />
            <span>{label}</span>
          </ToggleGroup.Item>
        ))}
      </ToggleGroup.Root>
    </div>
  );
}
