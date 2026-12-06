import { fileURLToPath } from "node:url";
import react from "@vitejs/plugin-react";
import { defineConfig } from "vite";

const local = (path: string) => fileURLToPath(new URL(path, import.meta.url));

export default defineConfig({
  root: local("./reader"),
  publicDir: local("./public"),
  plugins: [react()],
  build: {
    outDir: local("../dist/vercel-notes/dist"),
    emptyOutDir: true,
    chunkSizeWarningLimit: 1500,
  },
});
