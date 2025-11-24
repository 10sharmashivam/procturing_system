import Head from "next/head";
import type { GetServerSideProps } from "next";
import styles from "../../styles/Home.module.css";
import { RiskSummaryCard } from "../components/RiskSummaryCard";
import { SessionList } from "../components/SessionList";
import type { RiskSummary, SessionSummary } from "../types/proctor";
import { getApiBase } from "../lib/api";

type HomeProps = {
  riskSummary: RiskSummary;
  sessions: SessionSummary[];
};

const FALLBACK_SUMMARY: RiskSummary = {
  sessions_observed: 0,
  average_risk_score: 0,
  high_risk_sessions: 0,
};

export default function Home({ riskSummary, sessions }: HomeProps) {
  return (
    <div className={styles.container}>
      <Head>
        <title>AI Proctoring Control Room</title>
      </Head>
      <section className={styles.hero}>
        <p className={styles.eyebrow}>Daylight Command</p>
        <h1>Monitor exams in real time</h1>
        <p>
          A bright, calm workspace showing the most recent AI signals and exam
          activity. Keep a pulse on risk levels without leaving your browser.
        </p>
      </section>

      <section className={styles.cardsGrid}>
        <RiskSummaryCard summary={riskSummary} />
        <SessionList sessions={sessions} />
      </section>
    </div>
  );
}

export const getServerSideProps: GetServerSideProps<HomeProps> = async () => {
  const apiBase = getApiBase();
  let riskSummary = FALLBACK_SUMMARY;
  let sessions: SessionSummary[] = [];

  try {
    const [riskRes, sessionRes] = await Promise.all([
      fetch(`${apiBase}/risk`, { cache: "no-store" }),
      fetch(`${apiBase}/sessions`, { cache: "no-store" }),
    ]);

    if (riskRes.ok) {
      riskSummary = (await riskRes.json()) as RiskSummary;
    }
    if (sessionRes.ok) {
      const data = (await sessionRes.json()) as { sessions: SessionSummary[] };
      sessions = data.sessions;
    }
  } catch (error) {
    console.error("Failed to load backend data", error);
  }

  return {
    props: {
      riskSummary,
      sessions,
    },
  };
};
