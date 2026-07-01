import { ReactNode } from 'react'
import { useNavigate } from 'react-router-dom'
import { useAuthStore } from '../store/authStore'
import { useWsStore } from '../store/wsStore'

const styles = {
  container: {
    minHeight: '100vh',
    background: '#0f172a',
    color: '#e2e8f0',
    fontFamily: "'Inter', system-ui, sans-serif",
  },
  header: {
    background: '#1e293b',
    borderBottom: '1px solid #334155',
    padding: '0 24px',
    height: 60,
    display: 'flex',
    alignItems: 'center',
    justifyContent: 'space-between' as const,
  },
  logo: {
    fontSize: 20,
    fontWeight: 700,
    color: '#10b981',
    letterSpacing: '-0.5px',
  },
  statusBar: {
    display: 'flex',
    alignItems: 'center',
    gap: 16,
  },
  indicator: (connected: boolean) => ({
    width: 8,
    height: 8,
    borderRadius: '50%',
    background: connected ? '#10b981' : '#ef4444',
    display: 'inline-block',
  }),
  badge: {
    background: '#1e293b',
    border: '1px solid #334155',
    borderRadius: 6,
    padding: '4px 12px',
    fontSize: 12,
    color: '#94a3b8',
  },
  button: {
    background: 'transparent',
    border: '1px solid #334155',
    borderRadius: 6,
    color: '#e2e8f0',
    padding: '6px 14px',
    cursor: 'pointer',
    fontSize: 13,
  },
  content: {
    padding: 24,
    maxWidth: 1200,
    margin: '0 auto',
  },
}

export default function Layout({ children }: { children: ReactNode }) {
  const navigate = useNavigate()
  const { user, logout } = useAuthStore()
  const connected = useWsStore((s) => s.connected)

  const handleLogout = () => {
    logout()
    navigate('/login')
  }

  return (
    <div style={styles.container}>
      <header style={styles.header}>
        <div style={styles.logo}>DevSecForge</div>
        <div style={styles.statusBar}>
          <span style={styles.badge}>
            <span style={styles.indicator(connected)} /> {connected ? 'Connected' : 'Disconnected'}
          </span>
          {user && (
            <>
              <span style={{ fontSize: 13, color: '#94a3b8' }}>{user.username}</span>
              <button style={styles.button} onClick={handleLogout}>Logout</button>
            </>
          )}
        </div>
      </header>
      <main style={styles.content}>{children}</main>
    </div>
  )
}
