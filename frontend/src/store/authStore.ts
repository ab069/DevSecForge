import { create } from 'zustand'
import axios from 'axios'

const api = axios.create({ baseURL: '/api/v1' })

interface AuthState {
  token: string | null
  user: { id: number; email: string; username: string } | null
  login: (username: string, password: string) => Promise<void>
  register: (email: string, username: string, password: string) => Promise<void>
  logout: () => void
  checkAuth: () => void
}

export const useAuthStore = create<AuthState>((set) => ({
  token: localStorage.getItem('devsecforge-auth'),
  user: null,

  login: async (username, password) => {
    const { data } = await api.post('/auth/login', { username, password })
    localStorage.setItem('devsecforge-auth', data.access_token)
    set({ token: data.access_token })
    const { data: userData } = await api.get('/auth/me', {
      headers: { Authorization: `Bearer ${data.access_token}` },
    })
    set({ user: userData })
  },

  register: async (email, username, password) => {
    await api.post('/auth/register', { email, username, password })
  },

  logout: () => {
    localStorage.removeItem('devsecforge-auth')
    set({ token: null, user: null })
  },

  checkAuth: async () => {
    const token = localStorage.getItem('devsecforge-auth')
    if (!token) return
    try {
      const { data } = await api.get('/auth/me', {
        headers: { Authorization: `Bearer ${token}` },
      })
      set({ token, user: data })
    } catch {
      localStorage.removeItem('devsecforge-auth')
      set({ token: null, user: null })
    }
  },
}))
