import "server-only";
import { db } from "@/lib/db";
import { getUserContest } from "@/lib/user-contest";
import type { Contest } from "@/generated/prisma/client";

/**
 * PDF de revisão semanal do CFO BM (mapas e resumos do edital inteiro, lido em 7 dias e relido toda semana). Gerado por
 * pipeline/build_revisao.py --concurso CBMPE_OFICIAL em material-pdf/revisao/cfo-bm.pdf; na produção, no R2 com a chave
 * material/revisao/cfo-bm.pdf (scripts/material-r2.ts --revisao). Gratuito e sem carimbo. Página temporária
 * /revisao-semanal (arte + PDF) e aviso no 1º acesso.
 */
export const REVISAO_PDF = { dir: "revisao", file: "cfo-bm", href: "/material/revisao/cfo-bm" } as const;
const ALVO: Contest[] = ["CBMPE_OFICIAL", "CBMPE_COMBO"];

/** Ligada só com REVISAO_SEMANAL=on (menu, tela e aviso): o PDF precisa estar no R2 antes (distribuição com OK do dono). */
export function revisaoSemanalEnabled(): boolean {
  return process.env.REVISAO_SEMANAL === "on";
}

/**
 * Quem estuda para o CFO BM: plano ativo ou em análise do CFO BM ou do combo CBMPE; sem plano, o concurso do perfil.
 * Administrador e parceiro sempre veem.
 */
export async function revisaoSemanalFor(user: { id: string; email: string; role: string; isPartner?: boolean }): Promise<boolean> {
  if (!revisaoSemanalEnabled()) return false;
  if (user.role !== "USER" || user.isPartner) return true;
  const plans = await db.plan.findMany({
    where: { userId: user.id, status: { in: ["ACTIVE", "PENDING_ANALYSIS"] } },
    select: { contest: true },
  });
  if (plans.length) return plans.some((p) => p.contest !== null && ALVO.includes(p.contest));
  return ALVO.includes(await getUserContest(user.email));
}
