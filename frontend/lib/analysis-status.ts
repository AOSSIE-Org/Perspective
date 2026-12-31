/** Stored in place of a result when the analysis request itself failed (network error, timeout, non-2xx). */
export const FAILED_ANALYSIS = { status: "error" } as const;

/**
 * Whether an analysis response reports a failure.
 *
 * The backend answers HTTP 200 even when a step fails and says so only in `status` (see backend/API.md).
 * Preset topics have no `status`, so a missing one is not a failure.
 */
export function isFailedAnalysis(data: unknown): boolean {
  if (typeof data !== "object" || data === null) return true;
  const { status } = data as { status?: unknown };
  return status !== undefined && status !== "success";
}
