"use client";

import Image from "next/image";
import Link from "next/link";
import { usePathname } from "next/navigation";
import { ArrowUpRight, Menu, X } from "lucide-react";
import { useEffect, useRef, useState } from "react";
import { appIcon } from "@stayza/brand";
import { ThemeSelector } from "@stayza/ui/theme/selector";

import { primaryNavigation } from "../../content/site-content";

const navigationRouteGroups: Readonly<Record<string, readonly string[]>> = {
  "/product": ["/features", "/how-it-works", "/demo"],
  "/pricing": ["/pilot"],
  "/resources": ["/faq", "/help", "/security", "/privacy", "/terms"],
  "/company": ["/founding-hotels", "/contact", "/get-started"],
};

function normalizePathname(pathname: string) {
  if (pathname === "/") return pathname;
  return pathname.replace(/\/+$/, "");
}

export function isExactCurrentPath(pathname: string, href: string) {
  return normalizePathname(pathname) === normalizePathname(href);
}

export function isCurrentPath(pathname: string, href: string) {
  const normalizedPathname = normalizePathname(pathname);
  const normalizedHref = normalizePathname(href);

  if (href === "/") {
    return normalizedPathname === normalizedHref;
  }
  if (
    normalizedPathname === normalizedHref ||
    normalizedPathname.startsWith(`${normalizedHref}/`)
  ) {
    return true;
  }
  return (
    navigationRouteGroups[href]?.some(
      (route) =>
        normalizedPathname === route ||
        normalizedPathname.startsWith(`${route}/`),
    ) ?? false
  );
}

export function PublicHeader() {
  const pathname = usePathname();
  const [menuOpen, setMenuOpen] = useState(false);
  const [scrolled, setScrolled] = useState(false);
  const brandRef = useRef<HTMLAnchorElement>(null);
  const menuButtonRef = useRef<HTMLButtonElement>(null);

  useEffect(() => {
    let animationFrame = 0;

    const updateScrollState = () => {
      window.cancelAnimationFrame(animationFrame);
      animationFrame = window.requestAnimationFrame(() => {
        setScrolled(window.scrollY > 16);
      });
    };

    updateScrollState();
    window.addEventListener("scroll", updateScrollState, { passive: true });

    return () => {
      window.cancelAnimationFrame(animationFrame);
      window.removeEventListener("scroll", updateScrollState);
    };
  }, []);

  useEffect(() => {
    if (!menuOpen) {
      return;
    }
    const closeOnEscape = (event: KeyboardEvent) => {
      if (event.key === "Escape") {
        setMenuOpen(false);
        window.requestAnimationFrame(() => menuButtonRef.current?.focus());
      }
    };
    document.addEventListener("keydown", closeOnEscape);
    return () => document.removeEventListener("keydown", closeOnEscape);
  }, [menuOpen]);

  useEffect(() => {
    const desktop = window.matchMedia("(min-width: 62.001rem)");
    const closeAtDesktop = (event: MediaQueryListEvent) => {
      if (event.matches && menuOpen) {
        setMenuOpen(false);
        window.requestAnimationFrame(() => brandRef.current?.focus());
      }
    };
    desktop.addEventListener("change", closeAtDesktop);
    return () => desktop.removeEventListener("change", closeAtDesktop);
  }, [menuOpen]);

  return (
    <>
      <a className="marketing-skip-link" href="#main-content">
        Skip to main content
      </a>
      <header
        className="marketing-header"
        data-home={pathname === "/"}
        data-menu-open={menuOpen}
        data-scrolled={scrolled}
      >
        <div className="marketing-container marketing-header__inner">
          <Link
            className="marketing-brand"
            href="/"
            aria-label="StayZa home"
            ref={brandRef}
          >
            <Image
              alt=""
              className="marketing-brand__icon"
              height={42}
              priority
              src={appIcon}
              width={42}
            />
            <span className="marketing-brand__wordmark">StayZa</span>
            <span className="marketing-brand__descriptor">
              AI front desk for hotels
            </span>
          </Link>

          <nav aria-label="Primary navigation" className="marketing-nav">
            {primaryNavigation.map((item) => (
              <Link
                aria-current={
                  isExactCurrentPath(pathname, item.href) ? "page" : undefined
                }
                data-active={
                  isCurrentPath(pathname, item.href) ? "true" : undefined
                }
                href={item.href}
                key={item.href}
                onClick={() => setMenuOpen(false)}
              >
                {item.label}
              </Link>
            ))}
          </nav>

          <div className="marketing-header__actions">
            <div className="marketing-theme-control">
              <ThemeSelector />
            </div>
            <Link
              aria-label="Existing customer sign in"
              className="marketing-header__signin"
              href="/login"
            >
              Sign in
            </Link>
            <Link className="marketing-header__cta" data-magnetic href="/demo">
              Explore demo
              <ArrowUpRight aria-hidden="true" size={16} strokeWidth={2.2} />
            </Link>
            <button
              aria-controls="marketing-mobile-menu"
              aria-expanded={menuOpen}
              aria-label={menuOpen ? "Close navigation" : "Open navigation"}
              className="marketing-menu-button"
              onClick={() => setMenuOpen((open) => !open)}
              ref={menuButtonRef}
              type="button"
            >
              {menuOpen ? (
                <X aria-hidden="true" size={22} />
              ) : (
                <Menu aria-hidden="true" size={22} />
              )}
            </button>
          </div>
        </div>

        <div
          aria-hidden={!menuOpen}
          className="marketing-mobile-menu"
          data-open={menuOpen}
          id="marketing-mobile-menu"
          inert={!menuOpen}
        >
          <nav aria-label="Mobile navigation" className="marketing-container">
            {primaryNavigation.map((item) => (
              <Link
                aria-current={
                  isExactCurrentPath(pathname, item.href) ? "page" : undefined
                }
                data-active={
                  isCurrentPath(pathname, item.href) ? "true" : undefined
                }
                href={item.href}
                key={item.href}
                onClick={() => setMenuOpen(false)}
              >
                {item.label}
                <ArrowUpRight aria-hidden="true" size={17} />
              </Link>
            ))}
            <Link
              className="marketing-mobile-menu__cta"
              href="/demo"
              onClick={() => setMenuOpen(false)}
            >
              Explore demo
            </Link>
            <Link href="/login" onClick={() => setMenuOpen(false)}>
              Existing hotel sign-in
            </Link>
          </nav>
        </div>
      </header>
    </>
  );
}
