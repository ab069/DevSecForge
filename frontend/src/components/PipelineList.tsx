import { useEffect, useState } from 'react'
import { usePipelineStore } from '../store/pipelineStore'

const styles = {
  list: {
    display: 'flex',
    flexDirection: 'column' as const,
    gap: 12,
  },
  card: {
    background: '#1e293b',
    border: '1px solid #334155',
    borderRadius: 10,
    padding: 16,
    cursor: 'pointer',
    transition: 'border-color 0.15s',
  },
  row: {
    display: 'flex',
    justifyContent: 'space-between' as const,
    alignItems: 'center',
  },
  name: {
    fontSize: 15,
    fontWeight: 600,
    color: '#f1f5f9',
  },
  badge: (status: string) => ({
    fontSize: 11,
    fontWeight: 600,
    padding: '3px 10px',
    borderRadius: 12,
    background: status === 'success' ? 'rgba(16,185,129,0.15)' : status === 'failed' ? 'rgba(239,68,68,0.15)' : 'rgba(234,179,8,0.15)',
    color: status === 'success' ? '#10b981' : status === 'failed' ? '#ef4444' : '#eab308',
  }),
  detail: {
    marginTop: 12,
    paddingTop: 12,
    borderTop: '1px solid #334155',
    fontSize: 13,
    color: '#94a3b8',
  },
  scoreBar: {
    marginTop: 8,
    height: 4,
    borderRadius: 2,
    background: '#334155',
    overflow: 'hidden' as const,
  },
  scoreFill: (score: number) => ({
    height: '100%',
    width: `${score}%`,
    borderRadius: 2,
    background: score >= 80 ? '#10b981' : score >= 50 ? '#eab308' : '#ef4444',
    transition: 'width 0.5s ease',
  }),
  meta: {
    fontSize: 12,
    color: '#64748b',
    marginTop: 4,
  },
  findingItem: {
    padding: '4px 0',
  },
}

function formatDate(d: string) {
  return new Date(d).toLocaleString()
}

function renderFindings(findings: any) {
  if (!findings || typeof findings !== 'object') return null
  return Object.entries(findings).map(([key, val]: any) => (
    <div key={key} style={styles.findingItem}>
      <strong style={{ color: '#e2e8f0' }}>{key.toUpperCase()}:</strong> {val.issues_found} issues ({val.severity})
    </div>
  ))
}

export default function PipelineList() {
  const { pipelines, fetchPipelines, loading } = usePipelineStore()
  const [expanded, setExpanded] = useState<number | null>(null)

  useEffect(() => {
    fetchPipelines()
  }, [fetchPipelines])

  return (
    <div style={styles.list}>
      <h3 style={{ color: '#f1f5f9', fontSize: 16, margin: '0 0 8px' }}>Pipelines</h3>
      {loading && <div style={{ color: '#94a3b8', fontSize: 13 }}>Loading...</div>}
      {!loading && pipelines.length === 0 && <div style={{ color: '#64748b', fontSize: 13 }}>No pipelines yet. Submit one above.</div>}
      {pipelines.map((p) => (
        <div key={p.id} style={styles.card} onClick={() => setExpanded(expanded === p.id ? null : p.id)}>
          <div style={styles.row}>
            <span style={styles.name}>{p.name}</span>
            <span style={styles.badge(p.status)}>{p.status}</span>
          </div>
          <div style={styles.meta}>{p.repo_url} ({p.branch})</div>
          <div style={styles.scoreBar}><div style={styles.scoreFill(p.compliance_score)} /></div>
          {expanded === p.id && (
            <div style={styles.detail}>
              <div>Compliance: {p.compliance_score}/100</div>
              <div>Risk: {p.risk_level}</div>
              <div>Created: {formatDate(p.created_at)}</div>
              <div style={{ marginTop: 8 }}>Findings:{renderFindings(typeof p.findings === 'string' ? JSON.parse(p.findings) : p.findings)}</div>
            </div>
          )}
        </div>
      ))}
    </div>
  )
}
