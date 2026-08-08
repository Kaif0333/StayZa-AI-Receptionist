import {
  apiErrorCatalog,
  operationDefinitions,
  type ApiErrorCode,
  type ApiOperations,
} from "./contracts.generated";
import {
  SessionRefreshCoordinationError,
  SessionRefreshCoordinator,
} from "./session-refresh";

export interface StayZaFieldError {
  code: string;
  field: string;
  message: string;
}

export interface StayZaResponse<T> {
  data: T;
  requestId: string;
  status: number;
  traceId: string;
}

interface ErrorEnvelopePayload {
  error: {
    code: ApiErrorCode;
    field_errors: StayZaFieldError[];
    message: string;
    retryable: boolean;
    support_reference: string;
  };
}

export class StayZaApiError extends Error {
  readonly code: ApiErrorCode;
  readonly fieldErrors: StayZaFieldError[];
  readonly requestId: string;
  readonly retryable: boolean;
  readonly status: number;
  readonly supportReference: string;
  readonly traceId: string;

  constructor(
    payload: ErrorEnvelopePayload["error"],
    metadata: { requestId: string; status: number; traceId: string },
  ) {
    super(payload.message);
    this.name = "StayZaApiError";
    this.code = payload.code;
    this.fieldErrors = payload.field_errors;
    this.requestId = metadata.requestId;
    this.retryable = payload.retryable;
    this.status = metadata.status;
    this.supportReference = payload.support_reference;
    this.traceId = metadata.traceId;
  }
}

type OperationId = keyof ApiOperations;
type Operation<K extends OperationId> = ApiOperations[K];
type ParameterInput<Name extends string, T> = keyof T extends never
  ? { [Key in Name]?: never }
  : { [Key in Name]: T };
type BodyInput<T> = [T] extends [undefined] ? { body?: never } : { body: T };

export type OperationInput<K extends OperationId> = ParameterInput<
  "path",
  Operation<K>["pathParams"]
> &
  ParameterInput<"query", Operation<K>["queryParams"]> &
  ParameterInput<"headers", Operation<K>["headerParams"]> &
  BodyInput<Operation<K>["body"]> & {
    signal?: AbortSignal;
    traceId?: string;
  };

export interface StayZaClientOptions {
  automaticSessionRefresh?: boolean;
  baseUrl: string;
  fetchImplementation?: typeof fetch;
  idFactory?: () => string;
  sessionAudience?: "admin" | "app";
  sessionRefreshCoordinator?: SessionRefreshCoordinator;
}

interface RuntimeInput {
  body?: unknown;
  headers?: Record<string, unknown>;
  path?: Record<string, unknown>;
  query?: Record<string, unknown>;
  signal?: AbortSignal;
  traceId?: string;
}

interface RequestMetadata {
  requestId: string;
  traceId: string;
}

const isObject = (value: unknown): value is Record<string, unknown> =>
  typeof value === "object" && value !== null;

const isApiErrorCode = (value: unknown): value is ApiErrorCode =>
  typeof value === "string" && Object.hasOwn(apiErrorCatalog, value);

const safeErrorPayload = (
  value: unknown,
): ErrorEnvelopePayload["error"] | undefined => {
  if (!isObject(value) || !isObject(value.error)) return undefined;
  const error = value.error;
  if (
    !isApiErrorCode(error.code) ||
    typeof error.message !== "string" ||
    typeof error.retryable !== "boolean" ||
    typeof error.support_reference !== "string" ||
    !Array.isArray(error.field_errors)
  ) {
    return undefined;
  }
  const fieldErrors = error.field_errors.filter(
    (item): item is StayZaFieldError =>
      isObject(item) &&
      typeof item.code === "string" &&
      typeof item.field === "string" &&
      typeof item.message === "string",
  );
  return {
    code: error.code,
    field_errors: fieldErrors,
    message: error.message,
    retryable: error.retryable,
    support_reference: error.support_reference,
  };
};

const defaultIdFactory = (): string => globalThis.crypto.randomUUID();
const SESSION_REFRESH_TIMEOUT_MS = 10_000;
const SESSION_REFRESH_TIMEOUT = Symbol("session-refresh-timeout");

export class StayZaClient {
  readonly #automaticSessionRefresh: boolean;
  readonly #baseUrl: string;
  readonly #fetch: typeof fetch;
  readonly #idFactory: () => string;
  readonly #sessionAudience: "admin" | "app";
  readonly #sessionRefreshCoordinator: SessionRefreshCoordinator;
  #csrfToken: string | undefined;

  constructor(options: StayZaClientOptions) {
    // Refresh rotation is a privileged browser capability. New consumers must
    // opt in explicitly so a public or differently-audienced origin cannot
    // acquire it accidentally.
    this.#automaticSessionRefresh = options.automaticSessionRefresh ?? false;
    this.#baseUrl = options.baseUrl.replace(/\/+$/, "");
    this.#fetch =
      options.fetchImplementation ?? globalThis.fetch.bind(globalThis);
    this.#idFactory = options.idFactory ?? defaultIdFactory;
    this.#sessionAudience = options.sessionAudience ?? "app";
    this.#sessionRefreshCoordinator =
      options.sessionRefreshCoordinator ??
      new SessionRefreshCoordinator(this.#baseUrl);
  }

  async request<K extends OperationId>(
    operationId: K,
    input: OperationInput<K>,
  ): Promise<StayZaResponse<Operation<K>["response"]>> {
    const runtimeInput = input as RuntimeInput;
    const definition = operationDefinitions[operationId];
    const requiresCsrf = definition.method !== "GET";
    if (requiresCsrf && this.#csrfToken === undefined) {
      await this.#refreshCsrf(runtimeInput.signal);
    }

    const observedRefreshGeneration =
      this.#sessionRefreshCoordinator.generation();
    let csrfRetried = false;
    let sessionRetried = false;

    while (true) {
      let result = await this.#send(definition, runtimeInput, requiresCsrf);
      if (result.response.ok) {
        return this.#success<Operation<K>["response"]>(
          result.response,
          result.metadata,
        );
      }

      let error = await this.#error(result.response, result.metadata);
      if (
        !csrfRetried &&
        requiresCsrf &&
        (error.code === "CSRF_INVALID" ||
          error.code === "CSRF_VALIDATION_FAILED")
      ) {
        csrfRetried = true;
        this.#csrfToken = undefined;
        await this.#refreshCsrf(runtimeInput.signal);
        result = await this.#send(definition, runtimeInput, true);
        if (result.response.ok) {
          return this.#success<Operation<K>["response"]>(
            result.response,
            result.metadata,
          );
        }
        error = await this.#error(result.response, result.metadata);
      }

      if (
        this.#automaticSessionRefresh &&
        !sessionRetried &&
        operationId !== "refresh_api_v1_auth_refresh_post" &&
        error.code === "AUTH_SESSION_EXPIRED"
      ) {
        sessionRetried = true;
        const recoveryController = new AbortController();
        let rejectBoundary: (reason: unknown) => void = () => undefined;
        const boundary = new Promise<never>((_resolve, reject) => {
          rejectBoundary = reject;
        });
        const timeout = globalThis.setTimeout(() => {
          recoveryController.abort();
          rejectBoundary(SESSION_REFRESH_TIMEOUT);
        }, SESSION_REFRESH_TIMEOUT_MS);
        const abortRecovery = () => {
          const reason =
            runtimeInput.signal?.reason ??
            new DOMException("The request was aborted", "AbortError");
          recoveryController.abort(reason);
          rejectBoundary(reason);
        };
        runtimeInput.signal?.addEventListener("abort", abortRecovery, {
          once: true,
        });
        if (runtimeInput.signal?.aborted === true) abortRecovery();
        try {
          await Promise.race([
            this.#sessionRefreshCoordinator.run(
              observedRefreshGeneration,
              recoveryController.signal,
              (sharedSignal) => this.#isSessionCurrent(sharedSignal),
              (sharedSignal) => this.#refreshSession(sharedSignal),
            ),
            boundary,
          ]);
        } catch (refreshError) {
          throw refreshError === SESSION_REFRESH_TIMEOUT ||
            refreshError instanceof SessionRefreshCoordinationError
            ? error
            : refreshError;
        } finally {
          globalThis.clearTimeout(timeout);
          runtimeInput.signal?.removeEventListener("abort", abortRecovery);
        }

        // A rotated session also rotates its CSRF binding. Never reuse the
        // previous in-memory value, including when another tab refreshed.
        this.#csrfToken = undefined;
        if (requiresCsrf) await this.#refreshCsrf(runtimeInput.signal);
        continue;
      }

      throw error;
    }
  }

  async #isSessionCurrent(signal: AbortSignal): Promise<boolean> {
    const definition =
      operationDefinitions[
        this.#sessionAudience === "admin"
          ? "current_admin_session_api_v1_auth_admin_session_get"
          : "current_session_api_v1_auth_session_get"
      ];
    const result = await this.#send(definition, { signal }, false);
    return result.response.ok;
  }

  async #refreshSession(signal: AbortSignal): Promise<void> {
    if (this.#csrfToken === undefined) await this.#refreshCsrf(signal);
    const definition = operationDefinitions.refresh_api_v1_auth_refresh_post;
    const result = await this.#send(
      definition,
      { body: { audience: this.#sessionAudience }, signal },
      true,
    );
    if (!result.response.ok) {
      throw await this.#error(result.response, result.metadata);
    }
    this.#csrfToken = undefined;
  }

  async #refreshCsrf(signal?: AbortSignal): Promise<void> {
    const metadata = this.#metadata();
    const response = await this.#fetch(
      `${this.#baseUrl}/api/v1/security/csrf`,
      {
        credentials: "include",
        headers: this.#baseHeaders(metadata),
        method: "GET",
        signal,
      },
    );
    if (!response.ok) throw await this.#error(response, metadata);
    const payload: unknown = await response.json();
    if (!isObject(payload) || typeof payload.csrf_token !== "string") {
      throw this.#fallbackError(response, metadata);
    }
    this.#csrfToken = payload.csrf_token;
  }

  async #send(
    definition: { method: string; path: string },
    input: RuntimeInput,
    includeCsrf: boolean,
  ): Promise<{ metadata: RequestMetadata; response: Response }> {
    const metadata = this.#metadata(input.traceId);
    const headers = this.#baseHeaders(metadata);
    for (const [name, value] of Object.entries(input.headers ?? {})) {
      if (value !== undefined) headers.set(name, String(value));
    }
    if (includeCsrf && this.#csrfToken !== undefined) {
      headers.set("X-CSRF-Token", this.#csrfToken);
    }
    let path = definition.path;
    for (const [name, value] of Object.entries(input.path ?? {})) {
      path = path.replace(`{${name}}`, encodeURIComponent(String(value)));
    }
    if (/\{[^}]+\}/.test(path))
      throw new TypeError("A required path parameter is missing");
    const url = new URL(`${this.#baseUrl}${path}`);
    for (const [name, value] of Object.entries(input.query ?? {})) {
      if (value === undefined || value === null) continue;
      const values = Array.isArray(value) ? value : [value];
      for (const item of values) url.searchParams.append(name, String(item));
    }
    const hasBody = input.body !== undefined;
    if (hasBody) headers.set("Content-Type", "application/json");
    const response = await this.#fetch(url.toString(), {
      body: hasBody ? JSON.stringify(input.body) : undefined,
      credentials: "include",
      headers,
      method: definition.method,
      signal: input.signal,
    });
    return { metadata, response };
  }

  #metadata(traceId?: string): RequestMetadata {
    const requestId = this.#idFactory();
    return { requestId, traceId: traceId ?? requestId };
  }

  #baseHeaders(metadata: RequestMetadata): Headers {
    return new Headers({
      Accept: "application/json",
      "X-Request-ID": metadata.requestId,
      "X-Trace-ID": metadata.traceId,
    });
  }

  async #success<T>(
    response: Response,
    metadata: RequestMetadata,
  ): Promise<StayZaResponse<T>> {
    const data =
      response.status === 204 || response.headers.get("Content-Length") === "0"
        ? undefined
        : await response.json();
    return {
      data: data as T,
      requestId: response.headers.get("X-Request-ID") ?? metadata.requestId,
      status: response.status,
      traceId: response.headers.get("X-Trace-ID") ?? metadata.traceId,
    };
  }

  async #error(
    response: Response,
    metadata: RequestMetadata,
  ): Promise<StayZaApiError> {
    let payload: unknown;
    try {
      payload = await response.json();
    } catch {
      return this.#fallbackError(response, metadata);
    }
    const safe = safeErrorPayload(payload);
    return safe === undefined
      ? this.#fallbackError(response, metadata)
      : new StayZaApiError(safe, {
          requestId: response.headers.get("X-Request-ID") ?? metadata.requestId,
          status: response.status,
          traceId: response.headers.get("X-Trace-ID") ?? metadata.traceId,
        });
  }

  #fallbackError(
    response: Response,
    metadata: RequestMetadata,
  ): StayZaApiError {
    const fallback = apiErrorCatalog.INTERNAL_ERROR;
    return new StayZaApiError(
      {
        code: "INTERNAL_ERROR",
        field_errors: [],
        message: fallback.message,
        retryable: fallback.retryable,
        support_reference: "",
      },
      {
        requestId: response.headers.get("X-Request-ID") ?? metadata.requestId,
        status: response.status,
        traceId: response.headers.get("X-Trace-ID") ?? metadata.traceId,
      },
    );
  }
}

export const createStayZaClient = (
  options: StayZaClientOptions,
): StayZaClient => new StayZaClient(options);
