import styles from "../../styles/Home.module.css";
import type { RiskSummary } from "../types/proctor";

type Props = {
  summary: RiskSummary;
};

export function RiskSummaryCard({ summary }: Props) {
  return (
    <section className={styles.riskCard}>
      <header>
        <p className={styles.eyebrow}>System Pulse</p>
        <h2>Risk Overview</h2>
      </header>
      <div className={styles.statsRow}>
        <div>
          <span className={styles.statValue}>{summary.sessions_observed}</span>
          <span className={styles.statLabel}>Sessions tracked</span>
        </div>
        <div>
          <span className={styles.statValue}>{summary.average_risk_score}</span>
          <span className={styles.statLabel}>Avg. risk</span>
        </div>
        <div>
          <span className={styles.statValue}>{summary.high_risk_sessions}</span>
          <span className={styles.statLabel}>High risk</span>
        </div>
      </div>
    </section>
  );
}

