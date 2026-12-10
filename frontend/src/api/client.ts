import type { ChatResponse, UploadResponse, ApiError, HealthResponse } from "../types";
import { healthAttemptBudget, healthBackoffMs, isRetryableHealthStatus } from "./healthRetry";

/** Render backend URL — used by Vercel proxy in vercel.json */
export const RENDER_BACKEND_URL = "https://finsight-ai-iw2a.onrender.com";

/** Resolve API base URL for fetch calls. */
export function getApiBaseUrl(): string {
  const envUrl = import.meta.env.VITE_API_URL?.trim();
  if (envUrl) {
    return envUrl.replace(/\/+$/, "").replace(/\/health$/i, "");
  }
  // Production: same-origin proxy via vercel.json → avoids CORS issues
  if (import.meta.env.PROD) return "/api";
  // Local dev: Vite proxy
  return "/api";
}

/** Human-readable API target for error messages. */
export function getApiDisplayUrl(): string {
  const base = getApiBaseUrl();
  if (base.startsWith("http")) return base;
  if (import.meta.env.PROD) return `${RENDER_BACKEND_URL} (via Vercel proxy)`;
  return "http://localhost:8000 (dev proxy)";
}

const API_BASE = getApiBaseUrl();
const HOSTED = import.meta.env.PROD;
const REQUEST_TIMEOUT_MS = 90000;
const OWNER_KEY = "finsight_owner_token";

export function getOwnerToken(): string {
  const existing = localStorage.getItem(OWNER_KEY);
  if (existing && /^[A-Za-z0-9_-]{8,128}$/.test(existing)) return existing;
  const created = crypto.randomUUID();
  localStorage.setItem(OWNER_KEY, created);
  return created;
}

class ApiConnectionError extends Error {
  constructor(message: string) {
    super(message);
    this.name = "ApiConnectionError";
  }
}

function sleep(ms: number): Promise<void> {
  return new Promise((resolve) => setTimeout(resolve, ms));
}

function formatDetail(detail: unknown, fallback: string): string {
  if (typeof detail === "string" && detail.trim()) return detail;
  if (Array.isArray(detail)) {
    const parts = detail
      .map((item) => {
        if (typeof item === "string") return item;
        if (item && typeof item === "object" && "msg" in item) {
          const record = item as { msg?: unknown; loc?: unknown[] };
          const msg = typeof record.msg === "string" ? record.msg : "";
          const loc = Array.isArray(record.loc)
            ? record.loc.filter((part) => part !== "body" && part !== "query").join(".")
            : "";
          return loc && msg ? `${loc}: ${msg}` : msg;
        }
        return "";
      })
      .filter(Boolean);
    if (parts.length) return parts.join(" ");
  }
  return fallback;
}

async function handleResponse<T>(response: Response): Promise<T> {
  if (!response.ok) {
    const fallback =
      response.status === 401
        ? "This browser session is not allowed to use that request."
        : response.status === 403
          ? "You do not have access to that document."
          : response.status === 429
            ? "Too many requests. Wait a minute and try again."
            : `The request failed (${response.status}).`;
    let message = fallback;
    try {
      const error: ApiError & { detail?: unknown } = await response.json();
      message = formatDetail(error.detail, fallback);
    } catch {
      // use the status fallback
    }
    throw new Error(message);
  }
  return response.json() as Promise<T>;
}

/** One attempt. Upload, chat, and research are not retried: they are not idempotent. */
async function apiFetch(path: string, init?: RequestInit): Promise<Response> {
  const url = `${API_BASE}${path}`;
  const controller = new AbortController();
  const timeout = setTimeout(() => controller.abort(), REQUEST_TIMEOUT_MS);

  try {
    return await fetch(url, {
      ...init,
      signal: controller.signal,
      headers: {
        "X-Owner-Token": getOwnerToken(),
        ...(init?.headers || {}),
      },
    });
  } catch (error) {
    const isAbort = error instanceof DOMException && error.name === "AbortError";
    if (!HOSTED) {
      throw new ApiConnectionError(
        isAbort
          ? "The local API did not respond in time. Start it from the backend folder with python run.py, then retry."
          : "The local API is not running. From the backend folder, run python run.py, then retry."
      );
    }
    if (isAbort) {
      throw new ApiConnectionError(
        "The hosted API timed out. If it was asleep, wait a minute and retry this action yourself."
      );
    }
    throw new ApiConnectionError(
      `Cannot reach the hosted API at ${getApiDisplayUrl()}. The free instance may be asleep.`
    );
  } finally {
    clearTimeout(timeout);
  }
}

function parseJson(text: string): unknown {
  if (!text.trim()) return null;
  try {
    return JSON.parse(text) as unknown;
  } catch {
    return null;
  }
}

export async function checkHealth(
  onPhase?: (phase: "checking" | "waking") => void
): Promise<HealthResponse> {
  const budget = healthAttemptBudget(HOSTED);
  const started = Date.now();
  let lastMessage = "Cannot reach the backend API.";

  for (let attempt = 1; attempt <= budget.attempts; attempt++) {
    if (Date.now() - started > budget.budgetMs) break;
    onPhase?.(attempt === 1 ? "checking" : "waking");
    const controller = new AbortController();
    const timeout = setTimeout(() => controller.abort(), budget.timeoutMs);
    try {
      const response = await fetch(`${API_BASE}/health`, {
        signal: controller.signal,
        headers: { "X-Owner-Token": getOwnerToken() },
      });
      const body = parseJson(await response.text());
      const record = body && typeof body === "object" ? (body as HealthResponse) : null;
      if (record && response.ok) return record;
      const retryable = isRetryableHealthStatus(response.status) || record === null;
      lastMessage = isRetryableHealthStatus(response.status)
        ? `The hosted API returned HTTP ${response.status} while waking up.`
        : record === null
          ? `The health check did not return JSON (HTTP ${response.status}).`
          : `The health check failed (HTTP ${response.status}).`;
      if (!retryable || attempt === budget.attempts) break;
    } catch (error) {
      const isAbort = error instanceof DOMException && error.name === "AbortError";
      lastMessage = isAbort
        ? "The health check timed out while the API was waking up."
        : !HOSTED
          ? "The local API is not running. From the backend folder, run python run.py, then retry."
          : "Cannot reach the hosted API. The free instance may be asleep.";
      if (attempt === budget.attempts) break;
    } finally {
      clearTimeout(timeout);
    }
    await sleep(healthBackoffMs(attempt));
  }

  throw new ApiConnectionError(lastMessage);
}

export async function uploadPdf(
  file: File,
  companyName?: string
): Promise<UploadResponse> {
  const formData = new FormData();
  formData.append("file", file);
  if (companyName?.trim()) {
    formData.append("company_name", companyName.trim());
  }

  const response = await apiFetch("/upload", {
    method: "POST",
    body: formData,
  });

  return handleResponse<UploadResponse>(response);
}

export async function sendChatMessage(
  question: string,
  documentId?: string
): Promise<ChatResponse> {
  const response = await apiFetch("/chat", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      question,
      document_id: documentId || null,
    }),
  });

  return handleResponse<ChatResponse>(response);
}

export async function startResearch(question: string, documentIds: string[]) {
  const response = await apiFetch("/research", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ question, document_ids: documentIds }),
  });
  return handleResponse<import("../types").ResearchRun>(response);
}

export async function fetchResearch(runId: string) {
  const response = await apiFetch(`/research/${runId}`);
  return handleResponse<import("../types").ResearchRun>(response);
}

export async function submitFeedback(runId: string, comment: string, changes?: { rule_file: string; changes: Record<string, number> }) {
  const response = await apiFetch(`/research/${runId}/feedback`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ comment, rule_file: changes?.rule_file, changes: changes?.changes }),
  });
  return handleResponse<{ feedback_id: string; proposal_id: string | null; status: string }>(response);
}

export async function approveProposal(proposalId: string) {
  const response = await apiFetch(`/rules/proposals/${proposalId}/approve`, { method: "POST" });
  return handleResponse<{ status: string; proposal_id: string }>(response);
}

export async function fetchBenchmark() {
  const response = await apiFetch("/benchmarks/latest");
  return handleResponse<import("../types").BenchmarkReport>(response);
}
