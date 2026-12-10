/** Pure helpers for health-check retries. Mutations do not use these. */

const RETRYABLE_STATUS = new Set([502, 503, 504]);

export function isRetryableHealthStatus(status: number): boolean {
  return RETRYABLE_STATUS.has(status);
}

/** Bounded exponential backoff: 500ms, 1s, 2s, 4s, then 8s. */
export function healthBackoffMs(attempt: number): number {
  const step = Math.max(0, attempt - 1);
  return Math.min(8000, 500 * 2 ** step);
}

export function healthAttemptBudget(hosted: boolean): { attempts: number; timeoutMs: number; budgetMs: number } {
  if (hosted) return { attempts: 4, timeoutMs: 50000, budgetMs: 120000 };
  return { attempts: 2, timeoutMs: 8000, budgetMs: 20000 };
}
