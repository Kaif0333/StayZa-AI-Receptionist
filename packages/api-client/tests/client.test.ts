import { readFileSync } from "node:fs";

import { describe, expect, it, vi } from "vitest";

import { StayZaApiError, createStayZaClient } from "../src/index";

const response = (
  status: number,
  body?: object,
  headers?: HeadersInit,
): Response =>
  new Response(body === undefined ? undefined : JSON.stringify(body), {
    status,
    headers: { "Content-Type": "application/json", ...headers },
  });

describe("StayZa API client", () => {
  it("uses cookie credentials, obtains CSRF, and exposes request identifiers", async () => {
    const fetchImplementation = vi
      .fn<typeof fetch>()
      .mockResolvedValueOnce(
        response(200, { csrf_token: "csrf-one", expires_in: 300 }),
      )
      .mockResolvedValueOnce(
        response(
          200,
          {},
          { "X-Request-ID": "server-request", "X-Trace-ID": "server-trace" },
        ),
      );
    let identifier = 0;
    const client = createStayZaClient({
      baseUrl: "https://api.stayza.example",
      fetchImplementation,
      idFactory: () => `client-id-${++identifier}`,
    });

    const result = await client.request("login_api_v1_auth_login_post", {
      body: {
        audience: "app",
        identifier: "owner@example.com",
        password: "a valid password",
      },
    });

    expect(fetchImplementation).toHaveBeenCalledTimes(2);
    expect(fetchImplementation.mock.calls[0]?.[0]).toBe(
      "https://api.stayza.example/api/v1/security/csrf",
    );
    expect(fetchImplementation.mock.calls[0]?.[1]).toMatchObject({
      credentials: "include",
      method: "GET",
    });
    expect(fetchImplementation.mock.calls[1]?.[1]).toMatchObject({
      credentials: "include",
      method: "POST",
    });
    const mutationHeaders = new Headers(
      fetchImplementation.mock.calls[1]?.[1]?.headers,
    );
    expect(mutationHeaders.get("X-CSRF-Token")).toBe("csrf-one");
    expect(mutationHeaders.get("X-Request-ID")).toBe("client-id-2");
    expect(result.requestId).toBe("server-request");
    expect(result.traceId).toBe("server-trace");
  });

  it("refreshes CSRF and retries a rejected mutation exactly once", async () => {
    const csrfError = {
      error: {
        code: "CSRF_INVALID",
        message: "Refresh the page and try again.",
        field_errors: [],
        retryable: false,
        support_reference: "SZ-CSRF",
      },
    };
    const fetchImplementation = vi
      .fn<typeof fetch>()
      .mockResolvedValueOnce(
        response(200, { csrf_token: "csrf-one", expires_in: 300 }),
      )
      .mockResolvedValueOnce(response(403, csrfError))
      .mockResolvedValueOnce(
        response(200, { csrf_token: "csrf-two", expires_in: 300 }),
      )
      .mockResolvedValueOnce(response(200, {}));
    const client = createStayZaClient({
      baseUrl: "https://api.stayza.example/",
      fetchImplementation,
      idFactory: () => "request-id",
    });

    await client.request("logout_api_v1_auth_logout_post", {});

    expect(fetchImplementation).toHaveBeenCalledTimes(4);
    const firstHeaders = new Headers(
      fetchImplementation.mock.calls[1]?.[1]?.headers,
    );
    const retryHeaders = new Headers(
      fetchImplementation.mock.calls[3]?.[1]?.headers,
    );
    expect(firstHeaders.get("X-CSRF-Token")).toBe("csrf-one");
    expect(retryHeaders.get("X-CSRF-Token")).toBe("csrf-two");
  });

  it("throws a typed safe API error", async () => {
    const fetchImplementation = vi.fn<typeof fetch>().mockResolvedValueOnce(
      response(
        401,
        {
          error: {
            code: "AUTH_SESSION_EXPIRED",
            message: "Your session has expired. Sign in again.",
            field_errors: [],
            retryable: false,
            support_reference: "SZ-EXPIRED",
          },
        },
        { "X-Request-ID": "expired-request", "X-Trace-ID": "expired-trace" },
      ),
    );
    const client = createStayZaClient({
      baseUrl: "https://api.stayza.example",
      fetchImplementation,
      idFactory: () => "request-id",
    });

    try {
      await client.request("current_session_api_v1_auth_session_get", {});
      throw new Error("Expected a typed API error");
    } catch (error) {
      expect(error).toBeInstanceOf(StayZaApiError);
      expect(error).toMatchObject({
        code: "AUTH_SESSION_EXPIRED",
        requestId: "expired-request",
        retryable: false,
        status: 401,
        supportReference: "SZ-EXPIRED",
        traceId: "expired-trace",
      });
    }
  });

  it("preserves abort errors and forwards the signal", async () => {
    const abortError = new DOMException(
      "The request was aborted",
      "AbortError",
    );
    const fetchImplementation = vi
      .fn<typeof fetch>()
      .mockRejectedValueOnce(abortError);
    const client = createStayZaClient({
      baseUrl: "https://api.stayza.example",
      fetchImplementation,
      idFactory: () => "request-id",
    });
    const controller = new AbortController();

    await expect(
      client.request("current_session_api_v1_auth_session_get", {
        signal: controller.signal,
      }),
    ).rejects.toBe(abortError);
    expect(fetchImplementation.mock.calls[0]?.[1]?.signal).toBe(
      controller.signal,
    );
  });

  it("contains no browser token persistence or bearer-token path", () => {
    const source = readFileSync(
      new URL("../src/client.ts", import.meta.url),
      "utf8",
    );

    expect(source).not.toMatch(
      /localStorage|sessionStorage|Authorization|Bearer/i,
    );
  });
});
