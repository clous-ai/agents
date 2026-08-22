export type JsonValue =
  | string
  | number
  | boolean
  | null
  | JsonValue[]
  | { [key: string]: JsonValue };

export interface ClousClientOptions {
  baseUrl?: string;
  apiKey?: string;
  accessToken?: string;
  timeoutMs?: number;
  fetchImpl?: typeof fetch;
  headers?: Record<string, string>;
}

export class ClousApiError extends Error {
  status: number;
  payload: unknown;
  requestId?: string;

  constructor(message: string, status: number, payload: unknown, requestId?: string) {
    super(message);
    this.name = "ClousApiError";
    this.status = status;
    this.payload = payload;
    if (requestId !== undefined) {
      this.requestId = requestId;
    }
  }
}

export class ClousClient {
  readonly baseUrl: string;
  private readonly apiKey: string | undefined;
  private readonly accessToken: string | undefined;
  private readonly timeoutMs: number;
  private readonly fetchImpl: typeof fetch;
  private readonly headers: Record<string, string>;

  constructor(options: ClousClientOptions = {}) {
    this.baseUrl = (options.baseUrl ?? env("CLOUS_API_BASE_URL") ?? "https://api.clous.app/v1").replace(/\/+$/, "");
    this.apiKey = options.apiKey ?? env("CLOUS_API_KEY");
    this.accessToken = options.accessToken ?? env("CLOUS_ACCESS_TOKEN");
    this.timeoutMs = options.timeoutMs ?? Number(env("CLOUS_API_TIMEOUT_MS") ?? 30000);
    this.fetchImpl = options.fetchImpl ?? fetch;
    this.headers = options.headers ?? {};
  }

  async request<T = unknown>(
    method: string,
    path: string,
    options: { body?: unknown; query?: Record<string, unknown>; authRequired?: boolean } = {},
  ): Promise<T> {
    const url = this.url(path, options.query);
    const controller = new AbortController();
    const timer = setTimeout(() => controller.abort(), this.timeoutMs);
    const headers: Record<string, string> = {
      Accept: "application/json",
      "User-Agent": "clous-sdk-typescript/0.1.0",
      ...this.headers,
    };
    let body: string | undefined;
    if (options.body !== undefined) {
      body = JSON.stringify(options.body);
      headers["Content-Type"] = "application/json";
    }
    if (options.authRequired ?? true) {
      const token = this.accessToken ?? this.apiKey;
      if (!token) {
        throw new Error("Set CLOUS_API_KEY, CLOUS_ACCESS_TOKEN, or pass a credential.");
      }
      headers.Authorization = `Bearer ${token}`;
    }

    try {
      const requestInit: RequestInit = {
        method,
        headers,
        signal: controller.signal,
      };
      if (body !== undefined) {
        requestInit.body = body;
      }
      const response = await this.fetchImpl(url, requestInit);
      const payload = await decodeResponse(response);
      if (!response.ok) {
        const requestId = response.headers.get("x-request-id") ?? undefined;
        throw new ClousApiError(errorMessage(payload) ?? `Clous API returned HTTP ${response.status}`, response.status, payload, requestId);
      }
      return payload as T;
    } finally {
      clearTimeout(timer);
    }
  }

  info<T = unknown>(): Promise<T> {
    return this.request<T>("GET", "/info/", { authRequired: false });
  }

  listObjectTypes<T = unknown>(): Promise<T> {
    return this.request<T>("GET", "/objects/types/");
  }

  listObjects<T = unknown>(objectType: string, query?: Record<string, unknown>): Promise<T> {
    const options = query === undefined ? {} : { query };
    return this.request<T>("GET", `/objects/${objectType}/`, options);
  }

  getObject<T = unknown>(objectType: string, objectId: string): Promise<T> {
    return this.request<T>("GET", `/objects/${objectType}/${objectId}/`);
  }

  createObject<T = unknown>(objectType: string, body: Record<string, unknown>): Promise<T> {
    return this.request<T>("POST", `/objects/${objectType}/`, { body });
  }

  updateObject<T = unknown>(objectType: string, objectId: string, body: Record<string, unknown>): Promise<T> {
    return this.request<T>("PATCH", `/objects/${objectType}/${objectId}/`, { body });
  }

  deleteObject<T = unknown>(objectType: string, objectId: string): Promise<T> {
    return this.request<T>("DELETE", `/objects/${objectType}/${objectId}/`);
  }

  createResponse<T = unknown>(body: Record<string, unknown>): Promise<T> {
    return this.request<T>("POST", "/responses/", { body });
  }

  getResponse<T = unknown>(runId: string): Promise<T> {
    return this.request<T>("GET", `/responses/${runId}/`);
  }

  listWebhookEvents<T = unknown>(): Promise<T> {
    return this.request<T>("GET", "/webhooks/events/");
  }

  private url(path: string, query?: Record<string, unknown>): string {
    const suffix = path.startsWith("/") ? path : `/${path}`;
    const url = new URL(`${this.baseUrl}${suffix}`);
    for (const [key, value] of Object.entries(query ?? {})) {
      if (value === undefined || value === null) continue;
      if (Array.isArray(value)) {
        for (const item of value) url.searchParams.append(key, String(item));
      } else {
        url.searchParams.set(key, String(value));
      }
    }
    return url.toString();
  }
}

export class A2AClient {
  private readonly client: ClousClient;
  private readonly origin: string;

  constructor(options: ClousClientOptions & { origin?: string } = {}) {
    this.origin = (options.origin ?? env("CLOUS_API_ORIGIN") ?? "https://api.clous.app").replace(/\/+$/, "");
    this.client = new ClousClient({ ...options, baseUrl: `${this.origin}/a2a` });
  }

  manifest<T = unknown>(): Promise<T> {
    return this.client.request<T>("GET", "/manifest/", { authRequired: false });
  }

  run<T = unknown>(body: Record<string, unknown>): Promise<T> {
    return this.client.request<T>("POST", "/runs/", { body });
  }

  status<T = unknown>(callId: string): Promise<T> {
    return this.client.request<T>("GET", `/status/${callId}/`);
  }

  streamUrl(callId: string): string {
    return `${this.origin}/a2a/streams/${callId}/`;
  }
}

export class OAuthClient {
  readonly origin: string;
  private readonly http: ClousClient;

  constructor(options: { origin?: string; fetchImpl?: typeof fetch; timeoutMs?: number } = {}) {
    this.origin = (options.origin ?? env("CLOUS_API_ORIGIN") ?? "https://api.clous.app").replace(/\/+$/, "");
    const clientOptions: ClousClientOptions = { baseUrl: this.origin };
    if (options.fetchImpl !== undefined) {
      clientOptions.fetchImpl = options.fetchImpl;
    }
    if (options.timeoutMs !== undefined) {
      clientOptions.timeoutMs = options.timeoutMs;
    }
    this.http = new ClousClient(clientOptions);
  }

  openidConfiguration<T = unknown>(): Promise<T> {
    return this.http.request<T>("GET", "/.well-known/openid-configuration", { authRequired: false });
  }

  protectedResource<T = unknown>(): Promise<T> {
    return this.http.request<T>("GET", "/.well-known/oauth-protected-resource", { authRequired: false });
  }

  authorizationUrl(input: {
    clientId: string;
    redirectUri: string;
    scope: string;
    state: string;
    codeChallenge: string;
  }): string {
    const url = new URL(`${this.origin}/oauth/authorize/`);
    url.searchParams.set("response_type", "code");
    url.searchParams.set("client_id", input.clientId);
    url.searchParams.set("redirect_uri", input.redirectUri);
    url.searchParams.set("scope", input.scope);
    url.searchParams.set("state", input.state);
    url.searchParams.set("code_challenge", input.codeChallenge);
    url.searchParams.set("code_challenge_method", "S256");
    return url.toString();
  }
}

export function buildMcpConfig(input: { platformUrl?: string; hrUrl?: string; employeeUrl?: string } = {}) {
  const base = (input.platformUrl ?? env("CLOUS_MCP_URL") ?? "https://mcp.clous.app/").replace(/\/+$/, "");
  return {
    mcpServers: {
      "clous-platform": { type: "http", url: `${base}/` },
      "clous-hr": { type: "http", url: input.hrUrl ?? `${base}/hr` },
      "clous-employee": { type: "http", url: input.employeeUrl ?? `${base}/employee` },
    },
  };
}

async function decodeResponse(response: Response): Promise<unknown> {
  if (response.status === 204) return null;
  const text = await response.text();
  if (!text) return null;
  const contentType = response.headers.get("content-type") ?? "";
  if (contentType.includes("json")) return JSON.parse(text);
  try {
    return JSON.parse(text);
  } catch {
    return text;
  }
}

function errorMessage(payload: unknown): string | undefined {
  if (payload && typeof payload === "object") {
    const data = payload as Record<string, unknown>;
    for (const key of ["error", "detail", "message"]) {
      const value = data[key];
      if (typeof value === "string") return value;
    }
  }
  return typeof payload === "string" ? payload : undefined;
}

function env(name: string): string | undefined {
  const candidate = globalThis as unknown as { process?: { env?: Record<string, string | undefined> } };
  return candidate.process?.env?.[name];
}
