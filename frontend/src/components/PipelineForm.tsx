import { useState } from 'react'
import { usePipelineStore } from '../store/pipelineStore'

const styles = {
  form: {
    background: '#1e293b',
    border: '1px solid #334155',
    borderRadius: 10,
    padding: 24,
    marginBottom: 24,
    display: 'flex',
    gap: 12,
    flexWrap: 'wrap' as const,
    alignItems: 'flex-end',
  },
  field: {
    display: 'flex',
    flexDirection: 'column' as const,
    gap: 4,
    flex: 1,
    minWidth: 180,
  },
  label: {
    fontSize: 12,
    color: '#94a3b8',
  },
  input: {
    background: '#0f172a',
    border: '1px solid #334155',
    borderRadius: 6,
    padding: '8px 12px',
    color: '#e2e8f0',
    fontSize: 14,
    outline: 'none',
  },
  button: {
    background: '#10b981',
    border: 'none',
    borderRadius: 6,
    padding: '9px 24px',
    color: '#fff',
    fontSize: 14,
    fontWeight: 600,
    cursor: 'pointer',
    whiteSpace: 'nowrap' as const,
  },
}

export default function PipelineForm() {
  const [name, setName] = useState('')
  const [repoUrl, setRepoUrl] = useState('')
  const [branch, setBranch] = useState('main')
  const submitPipeline = usePipelineStore((s) => s.submitPipeline)
  const fetchPipelines = usePipelineStore((s) => s.fetchPipelines)
  const fetchStats = usePipelineStore((s) => s.fetchStats)

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    if (!name || !repoUrl) return
    await submitPipeline({ name, repo_url: repoUrl, branch })
    setName('')
    setRepoUrl('')
    setBranch('main')
    fetchPipelines()
    fetchStats()
  }

  return (
    <form style={styles.form} onSubmit={handleSubmit}>
      <div style={styles.field}>
        <label style={styles.label}>Pipeline Name</label>
        <input style={styles.input} value={name} onChange={(e) => setName(e.target.value)} placeholder="e.g. backend-ci" />
      </div>
      <div style={styles.field}>
        <label style={styles.label}>Repo URL</label>
        <input style={styles.input} value={repoUrl} onChange={(e) => setRepoUrl(e.target.value)} placeholder="https://github.com/user/repo" />
      </div>
      <div style={{ ...styles.field, minWidth: 120 }}>
        <label style={styles.label}>Branch</label>
        <input style={styles.input} value={branch} onChange={(e) => setBranch(e.target.value)} />
      </div>
      <button style={styles.button} type="submit">Run Pipeline</button>
    </form>
  )
}
