import { NextResponse } from "next/server";

export function proxy() {
  // This interceptor adds browser-facing safeguards only. FastAPI validates the
  // host-only session cookie, audience, tenant context, and every permission.
  const response = NextResponse.next();
  response.headers.set("X-Robots-Tag", "noindex, nofollow, noarchive");
  return response;
}

export const config = {
  matcher: [
    "/overview/:path*",
    "/account/:path*",
    "/sessions/:path*",
    "/properties/:path*",
    "/team/:path*",
  ],
};
