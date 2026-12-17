// @lovable.dev/vite-tanstack-config already includes the following — do NOT add them manually
// or the app will break with duplicate plugins:
//   - tanstackStart, viteReact, tailwindcss, tsConfigPaths, cloudflare (build-only),
//     componentTagger (dev-only), VITE_* env injection, @ path alias, React/TanStack dedupe,
//     error logger plugins, and sandbox detection (port/host/strictPort).
// You can pass additional config via defineConfig({ vite: { ... } }) if needed.
import { defineConfig } from "@lovable.dev/vite-tanstack-config";
import { nitro } from "nitro/vite";

// Self-hosted: Cloudflare Workers preset o'chirilgan, o'rniga nitro node-server
// (chiqish: .output/server/index.mjs, `node` bilan ishga tushadi).
// src/server.ts — SSR xato o'rami (fetch handler), TanStack Start entry sifatida qoladi.
export default defineConfig({
  cloudflare: false,
  tanstackStart: {
    server: { entry: "server" },
  },
  plugins: [nitro({ preset: "node-server" })],
  vite: {
    server: {
      allowedHosts: ["altimashop.uz", "www.altimashop.uz", "api.altimashop.uz"],
    },
  },
});
