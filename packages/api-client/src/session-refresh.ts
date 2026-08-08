export interface SessionRefreshStorage {
  getItem(key: string): string | null;
  setItem(key: string, value: string): void;
}

export interface SessionRefreshLockManager {
  request<T>(
    name: string,
    signal: AbortSignal,
    callback: () => Promise<T>,
  ): Promise<T>;
}

export interface SessionRefreshCoordinatorOptions {
  idFactory?: () => string;
  lockManager?: SessionRefreshLockManager | null;
  storage?: SessionRefreshStorage | null;
}

export class SessionRefreshCoordinationError extends Error {
  constructor() {
    super("The session refresh could not be coordinated safely.");
    this.name = "SessionRefreshCoordinationError";
  }
}

const fallbackIdFactory = (): string =>
  globalThis.crypto?.randomUUID?.() ??
  `${Date.now().toString(36)}-${Math.random().toString(36).slice(2)}`;
const SESSION_REFRESH_COORDINATION_TIMEOUT_MS = 10_000;

function browserStorage(): SessionRefreshStorage | undefined {
  try {
    return typeof globalThis.localStorage === "undefined"
      ? undefined
      : globalThis.localStorage;
  } catch {
    return undefined;
  }
}

function browserLockManager(): SessionRefreshLockManager | undefined {
  if (typeof globalThis.navigator === "undefined") return undefined;
  const locks = globalThis.navigator.locks;
  if (locks === undefined) return undefined;
  return {
    request: (name, signal, callback) =>
      locks.request(name, { mode: "exclusive", signal }, () => callback()),
  };
}

export class SessionRefreshCoordinator {
  readonly #generationKey: string;
  readonly #idFactory: () => string;
  #inFlight: Promise<void> | undefined;
  readonly #lockManager: SessionRefreshLockManager | undefined;
  readonly #lockName: string;
  #memoryGeneration = "initial";
  readonly #storage: SessionRefreshStorage | undefined;

  constructor(
    namespace: string,
    options: SessionRefreshCoordinatorOptions = {},
  ) {
    const key = encodeURIComponent(namespace);
    this.#generationKey = `stayza:session-refresh:${key}:generation`;
    this.#lockName = `stayza:session-refresh:${namespace}`;
    this.#idFactory = options.idFactory ?? fallbackIdFactory;
    this.#lockManager =
      options.lockManager === null
        ? undefined
        : (options.lockManager ?? browserLockManager());
    this.#storage =
      options.storage === null
        ? undefined
        : (options.storage ?? browserStorage());
  }

  generation(): string {
    if (this.#storage !== undefined) {
      try {
        return (
          this.#storage.getItem(this.#generationKey) ?? this.#memoryGeneration
        );
      } catch {
        // The session probe under Web Locks remains authoritative.
      }
    }
    return this.#memoryGeneration;
  }

  async run(
    observedGeneration: string,
    signal: AbortSignal,
    isSessionCurrent: (sharedSignal: AbortSignal) => Promise<boolean>,
    refresh: (sharedSignal: AbortSignal) => Promise<void>,
  ): Promise<void> {
    if (this.#inFlight === undefined) {
      const sharedController = new AbortController();
      const timeout = globalThis.setTimeout(() => {
        sharedController.abort(new SessionRefreshCoordinationError());
      }, SESSION_REFRESH_COORDINATION_TIMEOUT_MS);
      this.#inFlight = this.#waitFor(
        this.#coordinate(
          observedGeneration,
          sharedController.signal,
          isSessionCurrent,
          refresh,
        ),
        sharedController.signal,
      ).finally(() => {
        globalThis.clearTimeout(timeout);
        this.#inFlight = undefined;
      });
    }

    const pending = this.#inFlight;
    await this.#waitFor(pending, signal);
  }

  async #waitFor(pending: Promise<void>, signal: AbortSignal): Promise<void> {
    signal.throwIfAborted();
    let rejectAbort: (reason: unknown) => void = () => undefined;
    const aborted = new Promise<never>((_resolve, reject) => {
      rejectAbort = reject;
    });
    const onAbort = () => {
      rejectAbort(
        signal.reason ??
          new DOMException("The request was aborted", "AbortError"),
      );
    };
    signal.addEventListener("abort", onAbort, { once: true });
    try {
      await Promise.race([pending, aborted]);
    } finally {
      signal.removeEventListener("abort", onAbort);
    }
  }

  async #coordinate(
    observedGeneration: string,
    signal: AbortSignal,
    isSessionCurrent: (sharedSignal: AbortSignal) => Promise<boolean>,
    refresh: (sharedSignal: AbortSignal) => Promise<void>,
  ): Promise<void> {
    if (this.#lockManager !== undefined) {
      await this.#lockManager.request(this.#lockName, signal, async () => {
        signal.throwIfAborted();
        await this.#refreshIfNeeded(
          observedGeneration,
          signal,
          isSessionCurrent,
          refresh,
        );
      });
      return;
    }

    // Server rendering and unit tests have one JavaScript context, where the
    // in-flight promise is sufficient. In a browser, localStorage cannot offer
    // a provably atomic compare-and-set lock, so absence of Web Locks fails
    // closed instead of risking refresh-token reuse and family revocation.
    if (typeof globalThis.window === "undefined") {
      await this.#refreshIfNeeded(
        observedGeneration,
        signal,
        isSessionCurrent,
        refresh,
      );
      return;
    }
    throw new SessionRefreshCoordinationError();
  }

  async #refreshIfNeeded(
    observedGeneration: string,
    signal: AbortSignal,
    isSessionCurrent: (sharedSignal: AbortSignal) => Promise<boolean>,
    refresh: (sharedSignal: AbortSignal) => Promise<void>,
  ): Promise<void> {
    signal.throwIfAborted();
    if (this.generation() !== observedGeneration) return;
    if (await isSessionCurrent(signal)) return;
    signal.throwIfAborted();
    await refresh(signal);
    this.#advanceGeneration();
  }

  #advanceGeneration(): void {
    const generation = this.#idFactory();
    this.#memoryGeneration = generation;
    if (this.#storage === undefined) return;
    try {
      this.#storage.setItem(this.#generationKey, generation);
    } catch {
      // The session was refreshed; Web Locks plus the session probe still stop
      // a waiting context from rotating the shared cookie a second time.
    }
  }
}
