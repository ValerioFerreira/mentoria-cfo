/**
 * Concursos cujos planos NÃO nascem liberados para ninguém além do administrador. Desde 07/12/2026 o "em análise" dura só
 * a requisição: `verifyAndActivate` (lib/plan/auto-verify.ts) confere e libera o plano logo depois de gravado.
 */
export const CONTESTS_HELD_FOR_REVIEW: readonly string[] = ["PCPE_AGENTE", "CBMPE_CFOA"];

interface Args {
  role?: string | null;
  partnerActive?: boolean | null;
  contest?: string | null;
  /** status pedido explicitamente por quem chama (ex.: refazer plano já liberado) */
  explicit?: "ACTIVE" | "PENDING_ANALYSIS";
  /** usuário de teste local: o plano já nasce liberado */
  testUser?: boolean;
}

/** Status inicial de um plano recém-gerado. */
export function initialPlanStatus({ role, partnerActive, contest, explicit, testUser }: Args): "ACTIVE" | "PENDING_ANALYSIS" {
  if (explicit) return explicit;
  if (role === "ADMIN" || testUser) return "ACTIVE";
  if (contest && CONTESTS_HELD_FOR_REVIEW.includes(contest)) return "PENDING_ANALYSIS";
  return partnerActive ? "ACTIVE" : "PENDING_ANALYSIS";
}
