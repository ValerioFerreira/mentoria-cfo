import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  // Arquivos lidos em tempo de execução por caminho montado (process.cwd()): sem isto o rastreamento da Vercel pode
  // deixá-los de fora e o material some em silêncio (índice) ou o carimbo falha (fontes).
  outputFileTracingIncludes: {
    "/*": ["content/material/index.json", "content/acervo/_pdfs-index.json", "content/directive/anchors.json", "src/assets/fonts/*.ttf"],
  },
  // /resumos passou a ser a página pública dos PDFs grátis (22/12/2026); o "Meus resumos" do aluno foi para /meus-resumos.
  // Os PDFs continuam em /resumos-gratis/<arquivo>.pdf (links já divulgados).
  async redirects() {
    return [
      { source: "/resumos-gratis", destination: "/resumos", permanent: false },
      { source: "/resumos/:disciplina", destination: "/meus-resumos/:disciplina", permanent: false },
    ];
  },
  turbopack: {
    rules: {
      "*.css": {
        loaders: ["@tailwindcss/turbopack"],
        as: "*.css",
      },
    },
  },
};

export default nextConfig;
