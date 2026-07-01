import { useWsStore } from '../store/wsStore'

const styles = {
  container: {
    background: '#1e293b',
    border: '1px solid #334155',
    borderRadius: 10,
    padding: 16,
    maxHeight: 300,
    overflowY: 'auto' as const,
    marginBottom: 24,
  },
  title: {
    fontSize: 14,
    fontWeight: 600,
    color: '#f1f5f9',
    marginBottom: 12,
  },
  event: {
    fontSize: 12,
    color: '#94a3b8',
    padding: '4px 0',
    borderBottom: '1px solid #1e293b',
    display: 'flex',
    gap: 8,
  },
  time: {
    color: '#64748b',
    whiteSpace: 'nowrap' as const,
  },
  empty: {
    color: '#64748b',
    fontSize: 12,
  },
}

export default function ScanFeed() {
  const events = useWsStore((s) => s.events)

  return (
    <div style={styles.container}>
      <div style={styles.title}>Live Scan Feed</div>
      {events.length === 0 && <div style={styles.empty}>No events yet. Submit a pipeline to see scan events.</div>}
      {events.map((evt, i) => (
        <div key={i} style={styles.event}>
          <span style={styles.time}>{new Date().toLocaleTimeString()}</span>
          <span>[{evt.type}]</span>
          <span>{JSON.stringify(evt.data).slice(0, 80)}</span>
        </div>
      ))}
    </div>
  )
}
