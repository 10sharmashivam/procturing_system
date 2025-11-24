const DEFAULT_API_BASE = "http://localhost:5000/api";

const API_BASE =
  process.env.API_BASE ??
  process.env.NEXT_PUBLIC_API_BASE ??
  DEFAULT_API_BASE;

async function handleResponse<T>(res: Response): Promise<T> {
  if (!res.ok) {
    const text = await res.text();
    throw new Error(text || `Request failed with status ${res.status}`);
  }
  return res.json() as Promise<T>;
}

export function getApiBase(): string {
  return API_BASE;
}

export async function fetchRiskSummary<T>(): Promise<T> {
  const res = await fetch(`${API_BASE}/risk`);
  return handleResponse<T>(res);
}

export async function fetchSessions<T>(): Promise<T> {
  const res = await fetch(`${API_BASE}/sessions`);
  return handleResponse<T>(res);
}

