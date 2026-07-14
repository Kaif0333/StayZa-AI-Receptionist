"use client";

import {
  createContext,
  useCallback,
  useContext,
  useEffect,
  useMemo,
  useState,
  useSyncExternalStore,
  type ReactNode,
} from "react";

import {
  isStayZaTheme,
  themeStorageKey,
  type StayZaTheme,
} from "./theme-types";

interface ThemeContextValue {
  theme: StayZaTheme;
  setTheme: (theme: StayZaTheme) => void;
}

const ThemeContext = createContext<ThemeContextValue | null>(null);

export interface ThemeProviderProps {
  children: ReactNode;
}

function applyTheme(theme: StayZaTheme) {
  document.documentElement.dataset.theme = theme;
}

interface ThemeStore {
  getSnapshot: () => StayZaTheme;
  setTheme: (theme: StayZaTheme) => void;
  subscribe: (listener: () => void) => () => void;
}

function createThemeStore(): ThemeStore {
  const listeners = new Set<() => void>();
  let memoryTheme: StayZaTheme | null = null;

  function readStoredTheme(): StayZaTheme | null {
    try {
      const stored = localStorage.getItem(themeStorageKey);
      return isStayZaTheme(stored) ? stored : null;
    } catch {
      return null;
    }
  }

  function getSnapshot(): StayZaTheme {
    const explicit = memoryTheme ?? readStoredTheme();
    if (explicit !== null) {
      return explicit;
    }
    return window.matchMedia("(prefers-color-scheme: dark)").matches
      ? "midnight-stay-dark"
      : "cloud-light";
  }

  function notify() {
    for (const listener of listeners) {
      listener();
    }
  }

  return {
    getSnapshot,
    setTheme(nextTheme) {
      try {
        localStorage.setItem(themeStorageKey, nextTheme);
        memoryTheme = null;
      } catch {
        memoryTheme = nextTheme;
      }
      applyTheme(nextTheme);
      notify();
    },
    subscribe(listener) {
      listeners.add(listener);
      const media = window.matchMedia("(prefers-color-scheme: dark)");
      const handleChange = () => listener();
      const handleStorage = (event: StorageEvent) => {
        if (event.key === themeStorageKey) {
          memoryTheme = null;
          listener();
        }
      };
      media.addEventListener("change", handleChange);
      window.addEventListener("storage", handleStorage);
      return () => {
        listeners.delete(listener);
        media.removeEventListener("change", handleChange);
        window.removeEventListener("storage", handleStorage);
      };
    },
  };
}

export function ThemeProvider({ children }: ThemeProviderProps) {
  const [store] = useState(createThemeStore);
  const theme = useSyncExternalStore<StayZaTheme>(
    store.subscribe,
    store.getSnapshot,
    () => "cloud-light",
  );

  useEffect(() => {
    applyTheme(theme);
  }, [theme]);

  const setTheme = useCallback(
    (nextTheme: StayZaTheme) => {
      store.setTheme(nextTheme);
    },
    [store],
  );

  const value = useMemo(() => ({ theme, setTheme }), [setTheme, theme]);
  return (
    <ThemeContext.Provider value={value}>{children}</ThemeContext.Provider>
  );
}

export function useStayZaTheme(): ThemeContextValue {
  const context = useContext(ThemeContext);
  if (context === null) {
    throw new Error("useStayZaTheme must be used within ThemeProvider");
  }
  return context;
}
