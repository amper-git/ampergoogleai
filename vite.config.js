import { defineConfig } from 'vite';
// CSS, JS e imagens ficam em /public e são servidos sem transformação,
// para que a página publicada continue idêntica ao protótipo aprovado.
export default defineConfig({
  server: { port: 5173 },
  build: { outDir: 'dist' }
});
