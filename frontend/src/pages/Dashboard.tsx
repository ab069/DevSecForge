import { useEffect } from 'react'
import { useNavigate } from 'react-router-dom'
import { useAuthStore } from '../store/authStore'
import { usePipelineStore } from '../store/pipelineStore'
import { useWebSocket } from '../hooks/useWebSocket'
import Layout from '../components/Layout'
import StatsCards from '../components/StatsCards'
import PipelineForm from '../components/PipelineForm'
import ScanFeed from '../components/ScanFeed'
import PipelineList from '../components/PipelineList'

export default function Dashboard() {
  const navigate = useNavigate()
  const token = useAuthStore((s) => s.token)
  const checkAuth = useAuthStore((s) => s.checkAuth)
  const fetchStats = usePipelineStore((s) => s.fetchStats)

  useWebSocket()

  useEffect(() => {
    checkAuth()
  }, [checkAuth])

  useEffect(() => {
    if (!token) {
      navigate('/login')
      return
    }
    fetchStats()
  }, [token, navigate, fetchStats])

  if (!token) return null

  return (
    <Layout>
      <StatsCards />
      <PipelineForm />
      <ScanFeed />
      <PipelineList />
    </Layout>
  )
}
