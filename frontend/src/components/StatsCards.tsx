import { usePipelineStore } from '../store/pipelineStore'

const styles = {
  grid: {
    display: 'grid',
    gridTemplateColumns: 'repeat(auto-fit, minmax(200px, 1fr))',
    gap: 16,
    marginBottom: 24,
  },
  card: {
    background: '#1e293b',
    border: '1px solid #334155',
    borderRadius: 10,
    padding: '20px 24px',
  },
  label: {
    fontSize: 12,
    color: '#94a3b8',
    textTransform: 'uppercase' as const,
    letterSpacing: '0.5px',
    marginBottom: 8,
  },
  value: {
    fontSize: 32,
    fontWeight: 700,
    color: '#f1f5f9',
  },
  accent: {
    color: '#10b981',
  },
}

export default function StatsCards() {
  const stats = usePipelineStore((s) => s.stats)

  return (
    <div style={styles.grid}>
      <div style={styles.card}>
        <div style={styles.label}>Total Pipelines</div>
        <div style={styles.value}>{stats.total}</div>
      </div>
      <div style={styles.card}>
        <div style={styles.label}>Passing</div>
        <div style={{ ...styles.value, ...styles.accent }}>{stats.passing}</div>
      </div>
      <div style={styles.card}>
        <div style={styles.label}>Avg Compliance</div>
        <div style={styles.value}>{stats.average_compliance}%</div>
      </div>
    </div>
  )
}
