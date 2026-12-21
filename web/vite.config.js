import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

export default defineConfig({
  plugins: [react()],
  // 예시 응답은 VITE_FIXTURES=1 로 켰을 때만 번들에 들어간다.
  define: { 'import.meta.env.VITE_FIXTURES': JSON.stringify(process.env.VITE_FIXTURES || '') },
  server: { proxy: { '/api': 'http://127.0.0.1:8000' } },
})
