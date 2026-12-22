// PDF de revisão semanal gratuito (/resumos-gratis/<arquivo>.pdf): público, sem login, sem carimbo e sem CPF. Só os arquivos
// da lista de lib/resumos-gratis.ts; lê do R2 (material/revisao/<arquivo>.pdf) ou do disco e entrega por streaming (a
// resposta comum da Vercel é limitada a 4,5 MB). O endereço leva ?v=<versão>, então o cache pode ser longo.
import type { NextRequest } from "next/server";
import { materialSource, readMaterialPdf, streamBytes } from "@/lib/material-storage";
import { resumoPorArquivo } from "@/lib/resumos-gratis";

export const runtime = "nodejs";
export const maxDuration = 60;

export async function GET(_req: NextRequest, ctx: RouteContext<"/resumos-gratis/[arquivo]">) {
  const { arquivo } = await ctx.params;
  const resumo = resumoPorArquivo(arquivo);
  if (!resumo) return new Response("Não encontrado.", { status: 404 });
  let pdf: Uint8Array | null;
  try {
    pdf = await readMaterialPdf("revisao", resumo.arquivo);
  } catch (err) {
    console.error("[resumos-gratis] falha ao ler o PDF do armazenamento", err instanceof Error ? err.message : "erro desconhecido");
    return new Response("Não foi possível abrir o PDF agora. Tente de novo em instantes.", { status: 502 });
  }
  if (!pdf) {
    console.error(`[resumos-gratis] PDF revisao/${resumo.arquivo} não encontrado (origem: ${materialSource()})`);
    return new Response("PDF indisponível no momento.", { status: 404 });
  }
  return new Response(streamBytes(pdf), {
    headers: {
      "Content-Type": "application/pdf",
      "Content-Length": String(pdf.length),
      "Content-Disposition": `inline; filename="mentoria-revisao-semanal-${resumo.arquivo}.pdf"`,
      "Cache-Control": "public, max-age=3600, s-maxage=86400",
    },
  });
}
