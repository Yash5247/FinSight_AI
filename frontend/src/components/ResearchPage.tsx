import { useMemo, useState } from "react";
import { Link } from "react-router-dom";
import { startResearch, submitFeedback } from "../api/client";
import { useDocuments } from "../context/DocumentContext";
import type { ResearchRun } from "../types";
import Button from "./ui/Button";
import Badge from "./ui/Badge";
import FadeIn from "./ui/FadeIn";

const FAILURE_COPY: Record<string, string> = {
  unsupported_material_financial_claim: "A financial claim is not supported by the retrieved text.",
  invalid_evidence_identifier: "A citation points at evidence that was not retrieved.",
  incorrect_deterministic_calculation: "A calculated number does not match the source figures.",
  fabricated_financial_figure: "A figure in the answer was not present in the evidence.",
  inconsistent_period_or_unit: "The periods, units, currency, or statement type do not match.",
  retrieval_timeout: "Retrieval timed out before the answer could be checked.",
};

function explainFailure(code: string): string {
  return FAILURE_COPY[code] ?? code.replace(/_/g, " ");
}

const MODES = [
  { id: "auto", label: "Auto", hint: "The planner chooses which agents run." },
  { id: "calculation", label: "Calculation", hint: "Ask for growth, margin, debt-to-equity, or ROE." },
  { id: "risk", label: "Risk", hint: "Ask for disclosed risks." },
  { id: "compare", label: "Compare", hint: "Select two reports, then ask for a comparison." },
] as const;

function promptFor(mode: string, question: string): string {
  if (mode === "calculation" && !/growth|margin|roe|debt/i.test(question)) return `What was revenue growth? ${question}`.trim();
  if (mode === "risk" && !/risk/i.test(question)) return `What risks are disclosed? ${question}`.trim();
  if (mode === "compare" && !/compare|versus|vs/i.test(question)) return `Compare ${question}`.trim();
  return question;
}

export default function ResearchPage() {
  const { documents, activeDocumentId, setActiveDocumentId } = useDocuments();
  const [selected, setSelected] = useState<string[]>(activeDocumentId ? [activeDocumentId] : []);
  const [mode, setMode] = useState<(typeof MODES)[number]["id"]>("auto");
  const [question, setQuestion] = useState("What was revenue growth?");
  const [run, setRun] = useState<ResearchRun | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [comment, setComment] = useState("");
  const [feedbackNote, setFeedbackNote] = useState<string | null>(null);

  const toggle = (id: string) => {
    setSelected((current) => (current.includes(id) ? current.filter((item) => item !== id) : [...current, id]));
    setActiveDocumentId(id);
  };

  const ask = async () => {
    const trimmed = question.trim();
    if (!trimmed || loading) return;
    setLoading(true);
    setError(null);
    setFeedbackNote(null);
    try {
      const result = await startResearch(promptFor(mode, trimmed), selected);
      setRun(result);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Research failed.");
    } finally {
      setLoading(false);
    }
  };

  const sendFeedback = async (approveThreshold: boolean) => {
    if (!run || !comment.trim()) return;
    setFeedbackNote(null);
    try {
      const response = await submitFeedback(
        run.run_id,
        comment.trim(),
        approveThreshold ? { rule_file: "evaluation.json", changes: { threshold: 80 } } : undefined
      );
      setFeedbackNote(
        response.proposal_id
          ? `Proposal ${response.proposal_id} is pending. It does not change rules until you approve it.`
          : "Feedback recorded. No rule was changed."
      );
    } catch (err) {
      setFeedbackNote(err instanceof Error ? err.message : "Feedback failed.");
    }
  };

  const companies = useMemo(() => {
    const names = new Set((run?.figures || []).map((figure) => figure.company_name || "Unknown"));
    return [...names];
  }, [run]);

  return (
    <div className="research-page">
      <FadeIn>
        <header className="page-header">
          <Badge variant="accent">Research</Badge>
          <h2>Ask across your reports</h2>
          <p>Scores, agent timing, and evidence come from this run. Nothing on this page is sample data.</p>
        </header>
      </FadeIn>

      <section className="research-panel" aria-labelledby="workspace-heading">
        <h3 id="workspace-heading">Workspace</h3>
        {documents.length === 0 ? (
          <p className="research-empty">No reports in this session yet. <Link to="/upload">Upload a PDF</Link> first. Chat still works after upload.</p>
        ) : (
          <ul className="research-docs">
            {documents.map((doc) => (
              <li key={doc.document_id}>
                <label>
                  <input
                    type="checkbox"
                    checked={selected.includes(doc.document_id)}
                    onChange={() => toggle(doc.document_id)}
                  />
                  <span>{doc.company_name || doc.filename}</span>
                  <span className="muted-text">{doc.page_count} pages</span>
                </label>
              </li>
            ))}
          </ul>
        )}
        <div className="mode-row" role="radiogroup" aria-label="Research mode">
          {MODES.map((item) => (
            <button key={item.id} type="button" className={mode === item.id ? "mode-chip active" : "mode-chip"} onClick={() => setMode(item.id)} aria-pressed={mode === item.id}>
              {item.label}
            </button>
          ))}
        </div>
        <p className="muted-text">{MODES.find((item) => item.id === mode)?.hint}</p>
        <textarea className="chat-input" value={question} onChange={(event) => setQuestion(event.target.value)} aria-label="Research question" />
        <Button onClick={ask} disabled={loading || !question.trim()}>
          {loading ? "Running research..." : "Run research"}
        </Button>
        {error && <div className="alert alert-error" role="alert">{error}</div>}
      </section>

      {!run && !loading && <p className="research-empty">Run a question to see agent timing, the quality gate, and evidence. Nothing here is prefilled.</p>}

      {run && (
        <>
          <section className="research-panel" aria-labelledby="answer-heading">
            <h3 id="answer-heading">Answer <span className={`status-pill status-${run.status}`}>{run.status}</span></h3>
            <p>{run.answer.answer_text || "No answer text was returned."}</p>
            <p className="muted-text">Rule version {run.rule_version} · {run.duration_ms} ms · {run.retrieval_count} evidence chunks · {run.llm_calls} judge calls</p>
          </section>

          <section className="research-panel" aria-labelledby="agents-heading">
            <h3 id="agents-heading">Agent execution</h3>
            <ol className="agent-list">
              {run.agents.map((agent) => (
                <li key={`${agent.agent}-${agent.started_at}`}>
                  <strong>{agent.agent}</strong>
                  <span className={`status-pill status-${agent.status}`}>{agent.status}</span>
                  <span>{agent.duration_ms} ms</span>
                  {agent.parallel_group && <span className="muted-text">parallel: {agent.parallel_group}</span>}
                  {agent.detail && <span className="muted-text">{agent.detail}</span>}
                </li>
              ))}
            </ol>
            <p className="muted-text">Prompt tokens {run.prompt_tokens ?? 0} · completion tokens {run.completion_tokens ?? 0} · estimated cost {run.estimated_cost_usd ?? "n/a"} USD using configured list prices.</p>
          </section>

          <section className="research-panel" aria-labelledby="quality-heading">
            <h3 id="quality-heading">Quality gate</h3>
            <p className="score-line">
              <strong>{run.evaluation.overall_score}</strong> / 100
              <span className={`status-pill ${run.evaluation.passed ? "status-ok" : "status-error"}`}>{run.evaluation.passed ? "passed" : "failed"}</span>
              <span className="muted-text">threshold {run.evaluation.threshold}</span>
            </p>
            {run.evaluation.judge_used && <p className="muted-text">Judge scores are estimates and were blended with rule checks. They are not a probability of correctness.</p>}
            <table className="research-table">
              <thead><tr><th>Metric</th><th>Score</th></tr></thead>
              <tbody>
                {run.evaluation.metrics.map((metric) => (
                  <tr key={metric.name}>
                    <td>{metric.name}</td>
                    <td>{metric.applicable ? metric.score : "n/a"}</td>
                  </tr>
                ))}
              </tbody>
            </table>
            {run.evaluation.hard_failures.length > 0 && (
              <div className="alert alert-error" role="alert">
                <ul>
                  {run.evaluation.hard_failures.map((code) => (
                    <li key={code}>{explainFailure(code)}</li>
                  ))}
                </ul>
              </div>
            )}
            {run.evaluation.unsupported_claims.length > 0 && <p>Unsupported claims: {run.evaluation.unsupported_claims.join(", ")}</p>}
            <h4>Attempts</h4>
            <ol>
              {run.attempts.map((attempt) => (
                <li key={attempt.attempt}>
                  Attempt {attempt.attempt}: score {attempt.evaluation.overall_score}, {attempt.evaluation.passed ? "passed" : "failed"} ({attempt.duration_ms} ms)
                  {attempt.feedback_in && <div className="muted-text">Feedback in: {attempt.feedback_in}</div>}
                  <div className="muted-text">{attempt.evaluation.feedback}</div>
                </li>
              ))}
            </ol>
          </section>

          <section className="research-panel" aria-labelledby="evidence-heading">
            <h3 id="evidence-heading">Evidence</h3>
            {run.evidence.length === 0 ? <p className="research-empty">No evidence was retrieved.</p> : (
              <ul className="evidence-list">
                {run.evidence.map((item) => (
                  <li key={item.evidence_id}>
                    <strong>{item.source}</strong> · page {item.page ?? "n/a"} · {item.evidence_id}
                    <p>{item.text}</p>
                    <p className="muted-text">Claims using this evidence: {run.answer.claims.filter((claim) => claim.evidence_ids.includes(item.evidence_id)).map((claim) => claim.claim_id).join(", ") || "none"}</p>
                  </li>
                ))}
              </ul>
            )}
            <label htmlFor="review-comment">Reviewer note</label>
            <textarea id="review-comment" className="chat-input" value={comment} onChange={(event) => setComment(event.target.value)} />
            <div className="mode-row">
              <Button type="button" onClick={() => sendFeedback(false)} disabled={!comment.trim()}>Save feedback</Button>
              <Button type="button" variant="secondary" onClick={() => sendFeedback(true)} disabled={!comment.trim()}>Propose threshold 80</Button>
            </div>
            <p className="muted-text">A proposal stays pending until approved. Reviewer text is not executed as code.</p>
            {feedbackNote && <p>{feedbackNote}</p>}
          </section>

          <section className="research-panel" aria-labelledby="compare-heading">
            <h3 id="compare-heading">Figures used in calculations</h3>
            {run.figures.length === 0 ? <p className="research-empty">No figures were extracted. Charts are omitted instead of showing placeholders.</p> : (
              <table className="research-table">
                <thead>
                  <tr><th>Company</th><th>Name</th><th>Period</th><th>Value</th><th>Unit</th><th>Currency</th><th>Statement</th></tr>
                </thead>
                <tbody>
                  {run.figures.map((figure) => (
                    <tr key={`${figure.evidence_id}-${figure.name}-${figure.period}`}>
                      <td>{figure.company_name || "Unknown"}</td>
                      <td>{figure.name}</td>
                      <td>{figure.period || "n/a"}</td>
                      <td>{figure.value ?? "n/a"}</td>
                      <td>{figure.unit || "n/a"}</td>
                      <td>{figure.currency || "n/a"}</td>
                      <td>{figure.statement}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            )}
            {companies.length > 1 && <p className="muted-text">Companies in this run: {companies.join(", ")}. Ratios are not mixed across currencies, units, or statement types.</p>}
          </section>
        </>
      )}
    </div>
  );
}
