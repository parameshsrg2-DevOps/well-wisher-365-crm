import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'
import vueRouter from 'unplugin-vue-router/vite'
import vueJsx from '@vitejs/plugin-vue-jsx'
import { ViteTailwindcss } from 'vite-plugin-vue-layouts/tailwind'

// https://vite.dev/config/
export default defineConfig({
  base: '/',
  plugins: [
    vue(),
    vueRouter(),
    vueJsx(),
    // ViteTailwindcss() // Optional: if using automatic Tailwind config
  ],
  resolve: {
    alias: {
      '@': '/src',
    },
  },
  server: {
    port: 3000,
    open: true,
    proxy: {
      '/api': {
        target: 'http://localhost:8001',
        changeOrigin: true,
        secure: false,
      },
      '/ws': {
        target: 'http://localhost:8001',
        changeOrigin: true,
        secure: false,
        ws: true,
      },
    },
  },
  build: {
    rollupOptions: {
      output: {
        assetFileNames: (assetInfo) => {
          const assetName = assetInfo.name || assetInfo.path
          let extType = assetName.split('.').pop() || 'assets'
          if (/\.png$|\.jpe?g$|\.gif$|\.svg$|\.webp$/.test(assetName)) {
            extType = 'assets/images'
          } else if (/\.css$/.test(assetName)) {
            extType = 'assets/css'
          } else if (/\.js$/.test(assetName)) {
            extType = 'assets/js'
          }
          return `${extType}/${assetName}`
        },
      },
    },
    sourcemap: true,
  },
})