export interface Citation {
  source: string;
  page: number | null;
  excerpt: string;
  score: number | null;
}

export interface UploadResponse {
  document_id: string;
  filename: string;
  company_name: string | null;
  page_count: number;
  chunk_count: number;
  message: string;
}

export interface ChatResponse {
  answer: string;
  citations: Citation[];
  document_id: string | null;
}

export interface ChatMessage {
  id: string;
  role: "user" | "assistant";
  content: string;
  citations?: Citation[];
  timestamp: Date;
}

export interface UploadedDocument {
  document_id: string;
  filename: string;
  company_name: string | null;
  page_count: number;
  chunk_count: number;
}

export interface ApiError {
  detail: string;
  error_type?: string;
}

export interface HealthResponse {
  status: string;
  version: string;
  environment: string;
  pinecone_index: string;
  configured: boolean;
  missing_env: string[];
}

export interface ResearchClaim {
  claim_id: string;
  text: string;
  kind: "verified_fact" | "derived_calculation" | "uncertain";
  evidence_ids: string[];
  metric?: string | null;
  value?: string | null;
  unit?: string | null;
  currency?: string | null;
  period?: string | null;
  company_name?: string | null;
}

export interface ResearchRun {
  run_id: string;
  question: string;
  status: string;
  duration_ms: number;
  retrieval_count: number;
  llm_calls: number;
  prompt_tokens: number | null;
  completion_tokens: number | null;
  estimated_cost_usd: string | null;
  rule_version: string;
  failure_reasons: string[];
  answer: { status: string; answer_text: string; claims: ResearchClaim[] };
  evaluation: {
    overall_score: number;
    threshold: number;
    passed: boolean;
    feedback: string;
    hard_failures: string[];
    unsupported_claims: string[];
    judge_used: boolean;
    judge_is_estimate: boolean;
    metrics: { name: string; score: number | null; applicable: boolean; detail: string }[];
  };
  agents: { agent: string; status: string; duration_ms: number; detail: string; parallel_group?: string | null; started_at: string; finished_at: string }[];
  attempts: { attempt: number; answer_status: string; feedback_in: string; duration_ms: number; evaluation: { overall_score: number; passed: boolean; feedback: string } }[];
  evidence: { evidence_id: string; source: string; page: number | null; text: string; company_name?: string | null }[];
  calculations: { metric: string; value: string | null; unit?: string | null; currency?: string | null; statement?: string | null; period_from?: string | null; period_to?: string | null; company_name?: string | null; missing: boolean; error?: string | null }[];
  figures: { name: string; value: string | null; currency?: string | null; unit?: string | null; period?: string | null; statement: string; company_name?: string | null; evidence_id: string }[];
  risks: { category: string; text: string; evidence_id: string; company_name?: string | null }[];
}

export interface BenchmarkSummary {
  cases: number;
  numeric_accuracy: number | null;
  correct_abstention: number | null;
  citation_precision: number | null;
  retrieval_recall: number | null;
  injection_rejection: number | null;
  hard_failure_handling: number | null;
  expected_text_present: number | null;
  mean_latency_ms: number;
  mean_retries: number;
  total_prompt_tokens: number;
  total_completion_tokens: number;
  estimated_cost_usd: string;
}

export interface BenchmarkReport {
  executed?: boolean;
  live_api: string;
  mode?: string;
  note?: string;
  detail?: string;
  case_count?: number;
  baseline?: BenchmarkSummary;
  upgraded?: BenchmarkSummary;
}
