import { describe, expect, it } from "vitest";
import { healthAttemptBudget, healthBackoffMs, isRetryableHealthStatus } from "./healthRetry";

describe("health retry policy", () => {
  it("retries gateway errors and leaves client errors alone", () => {
    expect(isRetryableHealthStatus(502)).toBe(true);
    expect(isRetryableHealthStatus(503)).toBe(true);
    expect(isRetryableHealthStatus(504)).toBe(true);
    expect(isRetryableHealthStatus(401)).toBe(false);
    expect(isRetryableHealthStatus(500)).toBe(false);
  });

  it("caps backoff at 8 seconds", () => {
    expect(healthBackoffMs(1)).toBe(500);
    expect(healthBackoffMs(2)).toBe(1000);
    expect(healthBackoffMs(3)).toBe(2000);
    expect(healthBackoffMs(6)).toBe(8000);
  });

  it("gives hosted cold starts a longer budget than local checks", () => {
    expect(healthAttemptBudget(true).timeoutMs).toBeGreaterThan(healthAttemptBudget(false).timeoutMs);
    expect(healthAttemptBudget(true).budgetMs).toBe(120000);
  });
});
