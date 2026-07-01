import { useEffect, useRef } from 'react'
import { useWsStore } from '../store/wsStore'

export function useWebSocket() {
  const wsRef = useRef<WebSocket | null>(null)
  const setConnected = useWsStore((s) => s.setConnected)
  const addEvent = useWsStore((s) => s.addEvent)

  useEffect(() => {
    const protocol = window.location.protocol === 'https:' ? 'wss:' : 'ws:'
    const wsUrl = `${protocol}//${window.location.host}/ws`
    const ws = new WebSocket(wsUrl)
    wsRef.current = ws

    ws.onopen = () => setConnected(true)
    ws.onclose = () => setConnected(false)
    ws.onerror = () => setConnected(false)

    ws.onmessage = (msg) => {
      try {
        const parsed = JSON.parse(msg.data)
        addEvent(parsed)
      } catch {}
    }

    const interval = setInterval(() => {
      if (ws.readyState === WebSocket.OPEN) {
        ws.send(JSON.stringify({ type: 'ping' }))
      }
    }, 30000)

    return () => {
      clearInterval(interval)
      ws.close()
    }
  }, [setConnected, addEvent])
}
