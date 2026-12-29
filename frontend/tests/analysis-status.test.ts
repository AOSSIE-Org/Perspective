import { describe, expect, it } from "vitest";
import { FAILED_ANALYSIS, isFailedAnalysis } from "@/lib/analysis-status";

describe("isFailedAnalysis", () => {
  it.each([
    ["a stopped workflow", { cleaned_text: "text", status: "stopped_due_to_error" }],
    ["an error status", { status: "error", error_from: "bias_detection", message: "groq unavailable" }],
    ["the stored failure marker", FAILED_ANALYSIS],
    ["null", null],
    ["a non-object body", "Internal Server Error"],
  ])("reports %s as failed", (_, data) => {
    expect(isFailedAnalysis(data)).toBe(true);
  });

  it.each([
    ["a successful result", { status: "success", score: 82 }],
    ["a preset topic without a status", { perspective: "other side", score: 91 }],
  ])("accepts %s", (_, data) => {
    expect(isFailedAnalysis(data)).toBe(false);
  });
});
