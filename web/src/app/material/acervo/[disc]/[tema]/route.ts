// PDF de um grande tema do acervo de seções (material-pdf/acervo/<disciplina>/<tema>.pdf, gerado por
// pipeline/build_material.py --concurso). Mesmo fluxo da rota dos volumes (/material/<disciplina>/<mNN>): lê do R2 (chave
// material/acervo/<disciplina>/<tema>.pdf) ou do disco, carimba nome e CPF e entrega por streaming. Diferença: o PDF é
// montado por concurso, então só abre se pertencer ao concurso de um plano do aluno (ou ao concurso escolhido no perfil);
// administrador e parceiro abrem qualquer um. Só existe com MATERIAL_ACERVO=on (lib/material.ts).
import type { NextRequest } from "next/server";
import { getCurrentUser } from "@/lib/auth/session";
import { hasBillingAccess } from "@/lib/billing/access";
import { formatCpf } from "@/lib/cpf";
import { db } from "@/lib/db";
import { acervoPdfAllowed } from "@/lib/material";
import { materialSource, readMaterialPdf, streamBytes } from "@/lib/material-storage";
import { stampPdf } from "@/lib/material-stamp";
import { getUserContest } from "@/lib/user-contest";

export const runtime = "nodejs";
export const maxDuration = 60;

export async function GET(req: NextRequest, ctx: { params: Promise<{ disc: string; tema: string }> }) {
  const { disc, tema } = await ctx.params;
  const pdfId = `acervo/${disc}/${tema}`;
  if (!/^[a-z-]+$/.test(disc) || !/^[a-z0-9-]+(~[0-9a-f]{6})?$/.test(tema) || !acervoPdfAllowed(pdfId, null, true)) {
    return new Response("Not found", { status: 404 });
  }
  const user = await getCurrentUser();
  if (!user) return new Response("Unauthorized", { status: 401 });
  if (!user.isPartner && user.accessExpiresAt && user.accessExpiresAt < new Date() && !(await hasBillingAccess(user.id))) {
    return new Response("Forbidden", { status: 403 });
  }
  const owner = await db.user.findUnique({ where: { id: user.id }, select: { id: true, name: true, email: true, cpf: true, role: true } });
  if (!owner) return new Response("Unauthorized", { status: 401 });
  const privileged = owner.role !== "USER" || user.isPartner;
  if (!privileged) {
    const plans = await db.plan.findMany({ where: { userId: owner.id }, select: { contest: true } });
    const contests = new Set<string>([...plans.flatMap((p) => (p.contest ? [p.contest] : [])), await getUserContest(owner.email)]);
    if (![...contests].some((k) => acervoPdfAllowed(pdfId, k))) return new Response("Forbidden", { status: 403 });
  }
  if (!owner.cpf && owner.role === "USER" && !user.isPartner) return Response.redirect(new URL("/perfil?cpf=necessario", req.url), 302);
  let pdf: Uint8Array | null;
  try {
    pdf = await readMaterialPdf(`acervo/${disc}`, tema);
  } catch (err) {
    console.error("[material] falha ao ler o PDF do armazenamento", err instanceof Error ? err.message : "erro desconhecido");
    return new Response("Não foi possível abrir o PDF agora.", { status: 502 });
  }
  if (!pdf) {
    console.error(`[material] PDF ${pdfId} não encontrado (origem: ${materialSource()})`);
    return new Response(`PDF indisponível no momento (origem: ${materialSource()}).`, { status: 404 });
  }
  // registra a abertura (garantia de 7 dias); falha aqui não impede a leitura
  try {
    await db.materialOpen.upsert({
      where: { userId_volumeId: { userId: owner.id, volumeId: pdfId } },
      create: { userId: owner.id, volumeId: pdfId },
      update: { lastOpenedAt: new Date(), opens: { increment: 1 } },
    });
  } catch (err) {
    console.error("[material] falha ao registrar a abertura do PDF", err instanceof Error ? err.message : "erro desconhecido");
  }
  let stamped: Uint8Array;
  try {
    stamped = await stampPdf(pdf, { id: owner.id, name: owner.name ?? owner.email, idLabel: owner.cpf ? `CPF ${formatCpf(owner.cpf)}` : owner.email.toUpperCase() });
  } catch (err) {
    console.error("[material] falha ao carimbar o PDF", err instanceof Error ? err.message : "erro desconhecido");
    return new Response("Não foi possível preparar o PDF agora.", { status: 500 });
  }
  return new Response(streamBytes(stamped), {
    headers: {
      "Content-Type": "application/pdf",
      "Content-Length": String(stamped.length),
      "Content-Disposition": `inline; filename="mentoria-${disc}-${tema.replace("~", "-")}.pdf"`,
      "Cache-Control": "private, no-store",
    },
  });
}
