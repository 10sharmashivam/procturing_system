export type Candidate = {
  id: number;
  name: string;
  email: string;
};

export type SessionSummary = {
  id: number;
  exam_name: string;
  candidate: Candidate;
  start_time: string;
  end_time: string | null;
  risk_score: number;
  event_count: number;
};

export type RiskSummary = {
  sessions_observed: number;
  average_risk_score: number;
  high_risk_sessions: number;
};

