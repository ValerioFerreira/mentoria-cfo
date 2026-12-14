// PDF de revisão semanal do CFO BM (material-pdf/revisao/cfo-bm.pdf, gerado por pipeline/build_revisao.py --concurso
// CBMPE_OFICIAL). Lê do R2 (chave material/revisao/cfo-bm.pdf) ou do disco e entrega por streaming, SEM carimbo e sem
// pedir CPF: o PDF é gratuito e de livre reprodução (decisão do dono, 14/12/2026). Só para quem estuda para o CFO BM.
import { getCurrentUser } from "@/lib/auth/session";
import { hasBillingAccess } from "@/lib/billing/access";
import { db } from "@/lib/db";
import { materialSource, readMaterialPdf, streamBytes } from "@/lib/material-storage";
import { REVISAO_PDF, revisaoSemanalFor } from "@/lib/revisao-semanal";

export const runtime = "nodejs";
export const maxDuration = 60;

export async function GET() {
  const user = await getCurrentUser();
  if (!user) return new Response("Unauthorized", { status: 401 });
  if (!user.isPartner && user.accessExpiresAt && user.accessExpiresAt < new Date() && !(await hasBillingAccess(user.id))) {
    return new Response("Forbidden", { status: 403 });
  }
  const owner = await db.user.findUnique({ where: { id: user.id }, select: { id: true, email: true, role: true } });
  if (!owner) return new Response("Unauthorized", { status: 401 });
  if (!(await revisaoSemanalFor({ id: owner.id, email: owner.email, role: owner.role, isPartner: user.isPartner }))) {
    return new Response("Forbidden", { status: 403 });
  }
  const pdfId = `${REVISAO_PDF.dir}/${REVISAO_PDF.file}`;
  let pdf: Uint8Array | null;
  try {
    pdf = await readMaterialPdf(REVISAO_PDF.dir, REVISAO_PDF.file);
  } catch (err) {
    console.error("[revisao] falha ao ler o PDF do armazenamento", err instanceof Error ? err.message : "erro desconhecido");
    return new Response("Não foi possível abrir o PDF agora.", { status: 502 });
  }
  if (!pdf) {
    console.error(`[revisao] PDF ${pdfId} não encontrado (origem: ${materialSource()})`);
    return new Response(`PDF indisponível no momento (origem: ${materialSource()}).`, { status: 404 });
  }
  try {
    await db.materialOpen.upsert({
      where: { userId_volumeId: { userId: owner.id, volumeId: pdfId } },
      create: { userId: owner.id, volumeId: pdfId },
      update: { lastOpenedAt: new Date(), opens: { increment: 1 } },
    });
  } catch (err) {
    console.error("[revisao] falha ao registrar a abertura do PDF", err instanceof Error ? err.message : "erro desconhecido");
  }
  return new Response(streamBytes(pdf), {
    headers: {
      "Content-Type": "application/pdf",
      "Content-Length": String(pdf.length),
      "Content-Disposition": 'inline; filename="mentoria-revisao-semanal-cfo-bm.pdf"',
      "Cache-Control": "private, no-store",
    },
  });
}
