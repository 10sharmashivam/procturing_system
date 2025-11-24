import styles from "../../styles/Home.module.css";
import type { SessionSummary } from "../types/proctor";

type Props = {
  sessions: SessionSummary[];
};

export function SessionList({ sessions }: Props) {
  if (!sessions.length) {
    return (
      <section className={styles.sessionsCard}>
        <h2>Live Sessions</h2>
        <p className={styles.muted}>No sessions found.</p>
      </section>
    );
  }

  return (
    <section className={styles.sessionsCard}>
      <header className={styles.sessionsHeader}>
        <div>
          <p className={styles.eyebrow}>Live Sessions</p>
          <h2>Exam Room Feed</h2>
        </div>
      </header>
      <ul className={styles.sessionList}>
        {sessions.map((session) => (
          <li key={session.id} className={styles.sessionItem}>
            <div>
              <p className={styles.sessionTitle}>{session.exam_name}</p>
              <p className={styles.sessionMeta}>
                {session.candidate.name} · Risk {session.risk_score.toFixed(2)}
              </p>
            </div>
            <span className={styles.sessionBadge}>
              {session.event_count} events
            </span>
          </li>
        ))}
      </ul>
    </section>
  );
}

