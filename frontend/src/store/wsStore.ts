import { create } from 'zustand'

interface PipelineEvent {
  type: string
  data: any
}

interface WsState {
  connected: boolean
  events: PipelineEvent[]
  setConnected: (val: boolean) => void
  addEvent: (evt: PipelineEvent) => void
  clearEvents: () => void
}

export const useWsStore = create<WsState>((set) => ({
  connected: false,
  events: [],
  setConnected: (val) => set({ connected: val }),
  addEvent: (evt) => set((s) => ({ events: [evt, ...s.events].slice(0, 100) })),
  clearEvents: () => set({ events: [] }),
}))
