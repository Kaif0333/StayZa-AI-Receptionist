import { readFileSync } from "node:fs";

import { describe, expect, it, vi } from "vitest";

import {
  SessionRefreshCoordinator,
  StayZaApiError,
  createStayZaClient,
  type SessionRefreshLockManager,
  type SessionRefreshStorage,
} from "../src/index";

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

    await client.request("logout_api_v1_auth_logout_post", {
      body: { audience: "app" },
    });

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

  it("throws a typed safe API error without implicitly enabling refresh", async () => {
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
      expect(fetchImplementation).toHaveBeenCalledTimes(1);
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

  it("refreshes an expired session and retries the original request exactly once", async () => {
    const expired = {
      error: {
        code: "AUTH_SESSION_EXPIRED",
        message: "Your session has expired. Sign in again.",
        field_errors: [],
        retryable: false,
        support_reference: "SZ-EXPIRED",
      },
    };
    const fetchImplementation = vi
      .fn<typeof fetch>()
      .mockResolvedValueOnce(response(401, expired))
      .mockResolvedValueOnce(response(401, expired))
      .mockResolvedValueOnce(
        response(200, { csrf_token: "refresh-csrf", expires_in: 300 }),
      )
      .mockResolvedValueOnce(response(200, { status: "authenticated" }))
      .mockResolvedValueOnce(
        response(200, {
          absolute_expires_at: "2026-08-05T00:00:00Z",
          audience: "app",
          created_at: "2026-08-04T00:00:00Z",
          current: true,
          id: "11111111-1111-4111-8111-111111111111",
          idle_expires_at: "2026-08-04T01:00:00Z",
          last_seen_at: "2026-08-04T00:00:00Z",
          mfa_level: "none",
        }),
      );
    const client = createStayZaClient({
      automaticSessionRefresh: true,
      baseUrl: "https://api.stayza.example",
      fetchImplementation,
      idFactory: () => "request-id",
    });

    const result = await client.request(
      "current_session_api_v1_auth_session_get",
      {},
    );

    expect(result.status).toBe(200);
    expect(fetchImplementation).toHaveBeenCalledTimes(5);
    expect(fetchImplementation.mock.calls.map(([url]) => String(url))).toEqual([
      "https://api.stayza.example/api/v1/auth/session",
      "https://api.stayza.example/api/v1/auth/session",
      "https://api.stayza.example/api/v1/security/csrf",
      "https://api.stayza.example/api/v1/auth/refresh",
      "https://api.stayza.example/api/v1/auth/session",
    ]);
    const refreshHeaders = new Headers(
      fetchImplementation.mock.calls[3]?.[1]?.headers,
    );
    expect(fetchImplementation.mock.calls[3]?.[1]).toMatchObject({
      body: JSON.stringify({ audience: "app" }),
      credentials: "include",
      method: "POST",
    });
    expect(refreshHeaders.get("X-CSRF-Token")).toBe("refresh-csrf");
  });

  it("obtains the rotated CSRF value before retrying an expired mutation", async () => {
    const expired = {
      error: {
        code: "AUTH_SESSION_EXPIRED",
        message: "Your session has expired. Sign in again.",
        field_errors: [],
        retryable: false,
        support_reference: "SZ-EXPIRED",
      },
    };
    const fetchImplementation = vi
      .fn<typeof fetch>()
      .mockResolvedValueOnce(
        response(200, { csrf_token: "csrf-before", expires_in: 300 }),
      )
      .mockResolvedValueOnce(response(401, expired))
      .mockResolvedValueOnce(response(401, expired))
      .mockResolvedValueOnce(response(200, { status: "authenticated" }))
      .mockResolvedValueOnce(
        response(200, { csrf_token: "csrf-after", expires_in: 300 }),
      )
      .mockResolvedValueOnce(response(204));
    const client = createStayZaClient({
      automaticSessionRefresh: true,
      baseUrl: "https://api.stayza.example",
      fetchImplementation,
      idFactory: () => "request-id",
    });

    await client.request("logout_api_v1_auth_logout_post", {
      body: { audience: "app" },
    });

    expect(fetchImplementation).toHaveBeenCalledTimes(6);
    const refreshHeaders = new Headers(
      fetchImplementation.mock.calls[3]?.[1]?.headers,
    );
    const retriedMutationHeaders = new Headers(
      fetchImplementation.mock.calls[5]?.[1]?.headers,
    );
    expect(refreshHeaders.get("X-CSRF-Token")).toBe("csrf-before");
    expect(fetchImplementation.mock.calls[3]?.[1]?.body).toBe(
      JSON.stringify({ audience: "app" }),
    );
    expect(retriedMutationHeaders.get("X-CSRF-Token")).toBe("csrf-after");
  });

  it("never recursively refreshes the refresh operation", async () => {
    const expired = {
      error: {
        code: "AUTH_SESSION_EXPIRED",
        message: "Your session has expired. Sign in again.",
        field_errors: [],
        retryable: false,
        support_reference: "SZ-EXPIRED",
      },
    };
    const fetchImplementation = vi
      .fn<typeof fetch>()
      .mockResolvedValueOnce(
        response(200, { csrf_token: "csrf-one", expires_in: 300 }),
      )
      .mockResolvedValueOnce(response(401, expired));
    const client = createStayZaClient({
      automaticSessionRefresh: true,
      baseUrl: "https://api.stayza.example",
      fetchImplementation,
      idFactory: () => "request-id",
    });

    await expect(
      client.request("refresh_api_v1_auth_refresh_post", {
        body: { audience: "app" },
      }),
    ).rejects.toMatchObject({ code: "AUTH_SESSION_EXPIRED" });
    expect(fetchImplementation).toHaveBeenCalledTimes(2);
  });

  it("does not start a second refresh when the one retried request also expires", async () => {
    const expired = {
      error: {
        code: "AUTH_SESSION_EXPIRED",
        message: "Your session has expired. Sign in again.",
        field_errors: [],
        retryable: false,
        support_reference: "SZ-EXPIRED",
      },
    };
    const fetchImplementation = vi
      .fn<typeof fetch>()
      .mockResolvedValueOnce(response(401, expired))
      .mockResolvedValueOnce(response(401, expired))
      .mockResolvedValueOnce(
        response(200, { csrf_token: "csrf-one", expires_in: 300 }),
      )
      .mockResolvedValueOnce(response(200, { status: "authenticated" }))
      .mockResolvedValueOnce(response(401, expired));
    const client = createStayZaClient({
      automaticSessionRefresh: true,
      baseUrl: "https://api.stayza.example",
      fetchImplementation,
      idFactory: () => "request-id",
    });

    await expect(
      client.request("current_session_api_v1_auth_session_get", {}),
    ).rejects.toMatchObject({ code: "AUTH_SESSION_EXPIRED" });
    const refreshRequests = fetchImplementation.mock.calls.filter(([url]) =>
      String(url).endsWith("/api/v1/auth/refresh"),
    );
    expect(refreshRequests).toHaveLength(1);
  });

  it("uses one in-tab refresh for simultaneous expired requests", async () => {
    let refreshed = false;
    let refreshRequests = 0;
    const expired = {
      error: {
        code: "AUTH_SESSION_EXPIRED",
        message: "Your session has expired. Sign in again.",
        field_errors: [],
        retryable: false,
        support_reference: "SZ-EXPIRED",
      },
    };
    const fetchImplementation = vi.fn<typeof fetch>(async (input) => {
      const url = String(input);
      if (url.endsWith("/api/v1/security/csrf")) {
        return response(200, { csrf_token: "csrf-one", expires_in: 300 });
      }
      if (url.endsWith("/api/v1/auth/refresh")) {
        refreshRequests += 1;
        await new Promise((resolve) => setTimeout(resolve, 10));
        refreshed = true;
        return response(200, { status: "authenticated" });
      }
      return refreshed ? response(200, {}) : response(401, expired);
    });
    const client = createStayZaClient({
      automaticSessionRefresh: true,
      baseUrl: "https://api.stayza.example",
      fetchImplementation,
      idFactory: () => "request-id",
    });

    await Promise.all([
      client.request("current_session_api_v1_auth_session_get", {}),
      client.request("organizations_api_v1_organizations_get", { query: {} }),
    ]);

    expect(refreshRequests).toBe(1);
  });

  it("keeps a shared in-tab refresh alive when one waiter is aborted", async () => {
    const coordinator = new SessionRefreshCoordinator(
      "cancellation-isolation",
      {
        lockManager: null,
        storage: null,
      },
    );
    const firstController = new AbortController();
    const secondController = new AbortController();
    let releaseRefresh: () => void = () => undefined;
    const refreshBarrier = new Promise<void>((resolve) => {
      releaseRefresh = resolve;
    });
    const refresh = vi.fn(async (sharedSignal: AbortSignal) => {
      await refreshBarrier;
      sharedSignal.throwIfAborted();
    });
    const probe = vi.fn(async () => false);

    const first = coordinator.run(
      "initial",
      firstController.signal,
      probe,
      refresh,
    );
    const second = coordinator.run(
      "initial",
      secondController.signal,
      probe,
      refresh,
    );
    const abortReason = new DOMException("First waiter stopped", "AbortError");
    const firstRejected = expect(first).rejects.toBe(abortReason);

    firstController.abort(abortReason);
    await firstRejected;
    releaseRefresh();
    await second;

    expect(probe).toHaveBeenCalledTimes(1);
    expect(refresh).toHaveBeenCalledTimes(1);
    expect(refresh.mock.calls[0]?.[0]).not.toBe(firstController.signal);
  });

  it("uses Web Locks and a non-secret generation marker across coordinators", async () => {
    const values = new Map<string, string>();
    const storage: SessionRefreshStorage = {
      getItem: (key) => values.get(key) ?? null,
      setItem: (key, value) => void values.set(key, value),
    };
    let lockTail = Promise.resolve();
    const lockManager: SessionRefreshLockManager = {
      request: async (_name, signal, callback) => {
        const predecessor = lockTail;
        let release: () => void = () => undefined;
        lockTail = new Promise<void>((resolve) => {
          release = () => resolve();
        });
        await predecessor;
        signal.throwIfAborted();
        try {
          return await callback();
        } finally {
          release();
        }
      },
    };
    let refreshed = false;
    let refreshRequests = 0;
    const expired = {
      error: {
        code: "AUTH_SESSION_EXPIRED",
        message: "Your session has expired. Sign in again.",
        field_errors: [],
        retryable: false,
        support_reference: "SZ-EXPIRED",
      },
    };
    const fetchImplementation = vi.fn<typeof fetch>(async (input) => {
      const url = String(input);
      if (url.endsWith("/api/v1/security/csrf")) {
        return response(200, { csrf_token: "csrf-one", expires_in: 300 });
      }
      if (url.endsWith("/api/v1/auth/refresh")) {
        refreshRequests += 1;
        await new Promise((resolve) => setTimeout(resolve, 5));
        refreshed = true;
        return response(200, { status: "authenticated" });
      }
      return refreshed ? response(200, {}) : response(401, expired);
    });
    const first = createStayZaClient({
      automaticSessionRefresh: true,
      baseUrl: "https://api.stayza.example",
      fetchImplementation,
      idFactory: () => "request-one",
      sessionRefreshCoordinator: new SessionRefreshCoordinator(
        "https://api.stayza.example",
        { idFactory: () => "tab-one", lockManager, storage },
      ),
    });
    const second = createStayZaClient({
      automaticSessionRefresh: true,
      baseUrl: "https://api.stayza.example",
      fetchImplementation,
      idFactory: () => "request-two",
      sessionRefreshCoordinator: new SessionRefreshCoordinator(
        "https://api.stayza.example",
        { idFactory: () => "tab-two", lockManager, storage },
      ),
    });

    await Promise.all([
      first.request("current_session_api_v1_auth_session_get", {}),
      second.request("current_session_api_v1_auth_session_get", {}),
    ]);

    expect(refreshRequests).toBe(1);
    expect([...values.values()].join(" ")).not.toMatch(/token|cookie|bearer/i);
  });

  it("uses the shared-cookie session probe when another locked context already refreshed", async () => {
    let lockTail = Promise.resolve();
    const lockManager: SessionRefreshLockManager = {
      request: async (_name, signal, callback) => {
        const predecessor = lockTail;
        let release: () => void = () => undefined;
        lockTail = new Promise<void>((resolve) => {
          release = () => resolve();
        });
        await predecessor;
        signal.throwIfAborted();
        try {
          return await callback();
        } finally {
          release();
        }
      },
    };
    let refreshed = false;
    let refreshRequests = 0;
    let sessionProbesAfterRefresh = 0;
    const expired = {
      error: {
        code: "AUTH_SESSION_EXPIRED",
        message: "Your session has expired. Sign in again.",
        field_errors: [],
        retryable: false,
        support_reference: "SZ-EXPIRED",
      },
    };
    let initialRequests = 0;
    const fetchImplementation = vi.fn<typeof fetch>(async (input) => {
      const url = String(input);
      if (url.endsWith("/api/v1/security/csrf")) {
        return response(200, { csrf_token: "csrf-one", expires_in: 300 });
      }
      if (url.endsWith("/api/v1/auth/refresh")) {
        refreshRequests += 1;
        await new Promise((resolve) => setTimeout(resolve, 5));
        refreshed = true;
        return response(200, { status: "authenticated" });
      }
      if (initialRequests < 2) {
        initialRequests += 1;
        return response(401, expired);
      }
      if (refreshed) sessionProbesAfterRefresh += 1;
      return refreshed ? response(200, {}) : response(401, expired);
    });
    const coordinator = () =>
      new SessionRefreshCoordinator("https://api.stayza.example", {
        lockManager,
        storage: null,
      });
    const first = createStayZaClient({
      automaticSessionRefresh: true,
      baseUrl: "https://api.stayza.example",
      fetchImplementation,
      idFactory: () => "request-one",
      sessionRefreshCoordinator: coordinator(),
    });
    const second = createStayZaClient({
      automaticSessionRefresh: true,
      baseUrl: "https://api.stayza.example",
      fetchImplementation,
      idFactory: () => "request-two",
      sessionRefreshCoordinator: coordinator(),
    });

    await Promise.all([
      first.request("current_session_api_v1_auth_session_get", {}),
      second.request("current_session_api_v1_auth_session_get", {}),
    ]);

    expect(refreshRequests).toBe(1);
    expect(sessionProbesAfterRefresh).toBeGreaterThanOrEqual(1);
  });

  it("fails closed in a browser without Web Locks instead of using a racy storage lease", async () => {
    vi.stubGlobal("window", {});
    try {
      const coordinator = new SessionRefreshCoordinator(
        "https://api.stayza.example",
        { lockManager: null, storage: null },
      );
      const refresh = vi.fn<() => Promise<void>>().mockResolvedValue();

      await expect(
        coordinator.run(
          "initial",
          new AbortController().signal,
          async () => false,
          refresh,
        ),
      ).rejects.toMatchObject({
        name: "SessionRefreshCoordinationError",
      });
      expect(refresh).not.toHaveBeenCalled();
    } finally {
      vi.unstubAllGlobals();
    }
  });

  it("sends the configured admin audience when an admin client refreshes", async () => {
    const expired = {
      error: {
        code: "AUTH_SESSION_EXPIRED",
        message: "Your session has expired. Sign in again.",
        field_errors: [],
        retryable: false,
        support_reference: "SZ-EXPIRED",
      },
    };
    const fetchImplementation = vi
      .fn<typeof fetch>()
      .mockResolvedValueOnce(response(401, expired))
      .mockResolvedValueOnce(response(401, expired))
      .mockResolvedValueOnce(
        response(200, { csrf_token: "admin-csrf", expires_in: 300 }),
      )
      .mockResolvedValueOnce(response(200, { status: "authenticated" }))
      .mockResolvedValueOnce(response(200, {}));
    const client = createStayZaClient({
      automaticSessionRefresh: true,
      baseUrl: "https://api.stayza.example",
      fetchImplementation,
      idFactory: () => "admin-request",
      sessionAudience: "admin",
    });

    await client.request(
      "current_admin_session_api_v1_auth_admin_session_get",
      {},
    );

    const refreshCall = fetchImplementation.mock.calls[3]?.[1];
    expect(refreshCall?.body).toBe(JSON.stringify({ audience: "admin" }));
    expect(new Headers(refreshCall?.headers).get("X-CSRF-Token")).toBe(
      "admin-csrf",
    );
  });

  it("bounds the full recovery path and preserves the original session error", async () => {
    vi.useFakeTimers();
    try {
      const expired = {
        error: {
          code: "AUTH_SESSION_EXPIRED",
          message: "Your session has expired. Sign in again.",
          field_errors: [],
          retryable: false,
          support_reference: "SZ-EXPIRED",
        },
      };
      const blockedLock: SessionRefreshLockManager = {
        request: <T>() => new Promise<T>(() => undefined),
      };
      const client = createStayZaClient({
        automaticSessionRefresh: true,
        baseUrl: "https://api.stayza.example",
        fetchImplementation: vi
          .fn<typeof fetch>()
          .mockResolvedValue(response(401, expired)),
        idFactory: () => "request-id",
        sessionRefreshCoordinator: new SessionRefreshCoordinator(
          "blocked-refresh",
          { lockManager: blockedLock, storage: null },
        ),
      });
      const request = client.request(
        "current_session_api_v1_auth_session_get",
        {},
      );
      const rejected = expect(request).rejects.toMatchObject({
        code: "AUTH_SESSION_EXPIRED",
        supportReference: "SZ-EXPIRED",
      });

      await vi.advanceTimersByTimeAsync(10_000);
      await rejected;
    } finally {
      vi.useRealTimers();
    }
  });
});
