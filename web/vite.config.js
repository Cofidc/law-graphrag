import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'

// mock 模式（npm run dev:mock）不需要后端；构建产物 web/dist 由 FastAPI 托管
export default defineConfig(({ mode }) => ({
  plugins: [vue()],
  base: '/',
  server: {
    port: 5173,
    proxy: {
      '/api': { target: 'http://127.0.0.1:18000', changeOrigin: true },
    },
  },
  build: {
    outDir: mode === 'mock' ? 'dist-mock' : 'dist',
    emptyOutDir: true,
    chunkSizeWarningLimit: 2000,
  },
}))
