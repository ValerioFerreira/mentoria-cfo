import "server-only";
import { db } from "@/lib/db";
import { acervoContests, acervoEnabled } from "@/lib/material";
import { revisaoSemanalFor } from "@/lib/revisao-semanal";
import { getUserContest } from "@/lib/user-contest";
import type { Contest } from "@/generated/prisma/client";

/** Avisos de novidade (pop-up). O id é gravado em `User.seenNotices` quando o aviso aparece. */
export const PDF_NOTICE = "pdf-proprio-2026-11";
export const RESCHEDULE_NOTICE = "reprogramar-2026-11";
export const CFO_BM_PDF_NOTICE = "pdf-cfo-bm-2026-12";
export const REVISAO_SEMANAL_NOTICE = "revisao-semanal-cfo-bm-2026-12";
export const SIMULADOS_NOTICE = "simulados-lancamento-2026-12";
export const KNOWN_NOTICES: readonly string[] = [PDF_NOTICE, RESCHEDULE_NOTICE, CFO_BM_PDF_NOTICE, REVISAO_SEMANAL_NOTICE, SIMULADOS_NOTICE];

async function noticeSeen(userId: string, id: string): Promise<boolean> {
  const u = await db.user.findUnique({ where: { id: userId }, select: { seenNotices: true } });
  return !u || u.seenNotices.includes(id);
}

/**
 * Aviso dos PDFs próprios do site: aparece uma única vez, no primeiro acesso depois da atualização, para quem tem plano
 * do CFOA ativo ou em análise (o material próprio da onda 1 é do edital do CFOA).
 */
export async function pdfNoticePending(userId: string): Promise<boolean> {
  if (await noticeSeen(userId, PDF_NOTICE)) return false;
  const plan = await db.plan.findFirst({
    where: { userId, contest: "CBMPE_CFOA", status: { in: ["ACTIVE", "PENDING_ANALYSIS"] } },
    select: { id: true },
  });
  return !!plan;
}

/**
 * Aviso dos PDFs do CFO BM (acervo por concurso): uma vez, para quem estuda para o CFO BM — plano ativo ou em análise do
 * CFO BM ou do combo CBMPE, ou o CFO BM escolhido no perfil. Só com o acervo ligado e o CFO BM liberado.
 */
export async function cfoBmPdfNoticePending(userId: string, userEmail: string): Promise<boolean> {
  if (!acervoEnabled() || !acervoContests().includes("CBMPE_OFICIAL")) return false;
  if (await noticeSeen(userId, CFO_BM_PDF_NOTICE)) return false;
  const alvo: Contest[] = ["CBMPE_OFICIAL", "CBMPE_COMBO"];
  // com plano ativo ou em análise, vale o concurso do plano; sem plano, o do perfil (cookie ou cadastro)
  const plans = await db.plan.findMany({
    where: { userId, status: { in: ["ACTIVE", "PENDING_ANALYSIS"] } },
    select: { contest: true },
  });
  if (plans.length) return plans.some((p) => p.contest !== null && alvo.includes(p.contest));
  return alvo.includes(await getUserContest(userEmail));
}

/** Aviso da função Reprogramar: uma única vez, na Missão de hoje de quem tem plano ativo (a página já confere o plano). */
export async function rescheduleNoticePending(userId: string): Promise<boolean> {
  return !(await noticeSeen(userId, RESCHEDULE_NOTICE));
}

/** Aviso da revisão semanal do CFO BM (peça A): uma vez, no primeiro acesso de quem estuda para o CFO BM. */
export async function revisaoSemanalNoticePending(user: { id: string; email: string; role: string; isPartner?: boolean }): Promise<boolean> {
  if (await noticeSeen(user.id, REVISAO_SEMANAL_NOTICE)) return false;
  return revisaoSemanalFor(user);
}

/** Aviso do lançamento dos simulados: uma vez, no primeiro acesso de quem pode fazê-los (o layout confere a liberação). */
export async function simuladosNoticePending(userId: string): Promise<boolean> {
  return !(await noticeSeen(userId, SIMULADOS_NOTICE));
}
