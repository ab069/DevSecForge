import { create } from 'zustand'
import axios from 'axios'
import { useAuthStore } from './authStore'

const api = axios.create({ baseURL: '/api/v1' })

api.interceptors.request.use((config) => {
  const token = useAuthStore.getState().token
  if (token) config.headers.Authorization = `Bearer ${token}`
  return config
})

interface Pipeline {
  id: number
  name: string
  repo_url: string
  branch: string
  status: string
  compliance_score: number
  risk_level: string
  findings: any
  created_at: string
}

interface Stats {
  total: number
  passing: number
  failing: number
  average_compliance: number
}

interface PipelineState {
  pipelines: Pipeline[]
  stats: Stats
  loading: boolean
  fetchPipelines: () => Promise<void>
  fetchStats: () => Promise<void>
  submitPipeline: (data: { name: string; repo_url: string; branch: string }) => Promise<void>
}

export const usePipelineStore = create<PipelineState>((set) => ({
  pipelines: [],
  stats: { total: 0, passing: 0, failing: 0, average_compliance: 0 },
  loading: false,

  fetchPipelines: async () => {
    set({ loading: true })
    try {
      const { data } = await api.get('/pipelines')
      set({ pipelines: data })
    } finally {
      set({ loading: false })
    }
  },

  fetchStats: async () => {
    try {
      const { data } = await api.get('/pipelines/stats')
      set({ stats: data })
    } catch {}
  },

  submitPipeline: async (pipelineData) => {
    await api.post('/pipelines', pipelineData)
  },
}))
