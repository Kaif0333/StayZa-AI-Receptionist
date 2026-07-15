import { NextResponse } from "next/server";

export function proxy() {
  // Browser routing is only a convenience boundary. FastAPI validates the
  // admin cookie audience, MFA level, permissions, and scoped support grants.
  const response = NextResponse.next();
  response.headers.set("X-Robots-Tag", "noindex, nofollow, noarchive");
  return response;
}

export const config = { matcher: ["/status/:path*"] };
