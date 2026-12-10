import { useEffect, useState } from "react";
import { fetchBenchmark } from "../api/client";
import type { BenchmarkReport, BenchmarkSummary } from "../types";
import FadeIn from "./ui/FadeIn";

function cell(value: number | null | undefined): string {
  if (value === null || value === undefined) return "n/a";
  return `${Math.round(value * 1000) / 10}%`;
}

function Row({ label, base, next }: { label: string; base: string; next: string }) {
  return (
    <tr>
      <th scope="row">{label}</th>
      <td>{base}</td>
      <td>{next}</td>
    </tr>
  );
}

function summaryRows(report: BenchmarkReport) {
  const base = report.baseline as BenchmarkSummary;
  const next = report.upgraded as BenchmarkSummary;
  return [
    ["Numeric accuracy", cell(base.numeric_accuracy), cell(next.numeric_accuracy)],
    ["Correct abstention", cell(base.correct_abstention), cell(next.correct_abstention)],
    ["Citation precision", cell(base.citation_precision), cell(next.citation_precision)],
    ["Retrieval recall", cell(base.retrieval_recall), cell(next.retrieval_recall)],
    ["Injection rejection", cell(base.injection_rejection), cell(next.injection_rejection)],
    ["Hard-failure handling", cell(base.hard_failure_handling), cell(next.hard_failure_handling)],
    ["Expected text present", cell(base.expected_text_present), cell(next.expected_text_present)],
    ["Mean latency", `${base.mean_latency_ms} ms`, `${next.mean_latency_ms} ms`],
    ["Mean retries", String(base.mean_retries), String(next.mean_retries)],
    ["Prompt tokens", String(base.total_prompt_tokens), String(next.total_prompt_tokens)],
    ["Estimated cost", `${base.estimated_cost_usd} USD`, `${next.estimated_cost_usd} USD`],
  ];
}

export default function BenchmarkPage() {
  const [report, setReport] = useState<BenchmarkReport | null>(null);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    fetchBenchmark().then(setReport).catch((err: unknown) => setError(err instanceof Error ? err.message : "Could not load benchmark."));
  }, []);

  return (
    <div className="research-page">
      <FadeIn>
        <header className="page-header">
          <h2>Benchmark</h2>
          <p>Baseline retrieval versus the verified pipeline, using the last result file the API returned.</p>
        </header>
      </FadeIn>
      {error && <div className="alert alert-error" role="alert">{error}</div>}
      {!report && !error && <p>Loading benchmark status...</p>}
      {report && report.live_api === "not_executed" && !report.baseline && (
        <p className="research-empty">{report.detail || "Live benchmark was not executed."}</p>
      )}
      {report?.baseline && report.upgraded && (
        <section className="research-panel">
          <p className="research-note">{report.note} Mode: {report.mode}. Live API: {report.live_api}. Cases: {report.case_count}.</p>
          <table className="research-table">
            <thead>
              <tr><th>Measure</th><th>Baseline</th><th>Verified pipeline</th></tr>
            </thead>
            <tbody>
              {summaryRows(report).map(([label, base, next]) => (
                <Row key={label} label={label} base={base} next={next} />
              ))}
            </tbody>
          </table>
        </section>
      )}
    </div>
  );
}
