// Conferência de um plano GRAVADO no banco contra o que o aluno pediu e contra as regras do ciclo (planner/verify.ts).
// Compartilhada entre a aprovação automática (lib/plan/auto-verify.ts, no servidor) e o relatório diário
// (scripts/verify-plans.ts). Sem "server-only": o script roda fora do Next.
import type { Contest, Prisma, PrismaClient } from "@/generated/prisma/client";
import { comboWeights, isCombo, mergeComboImportance } from "@/lib/combos";
import { diffDays } from "@/lib/planner/dates";
import type { Catalog, Known, Level, PlanRequest, SegmentsByAula } from "@/lib/planner/types";
import { verifyPlan, type VerifyActivity, type VerifyPlan, type VerifyReport } from "@/lib/planner/verify";

const ymd = (d: Date) => d.toISOString().slice(0, 10);

export interface SavedPlanContext {
  catalog: Catalog;
  segments: SegmentsByAula;
  /** trechos com resumo analítico no banco */
  summaries: Set<string>;
}

/** Notas de importância por trecho de um concurso (combo = união dos editais dos membros, como no assistente). */
export function importanceLoader(client: PrismaClient) {
  const cache = new Map<string, Record<string, number | null>>();
  return async (c: Contest, priority?: string): Promise<Record<string, number | null> | undefined> => {
    const key = `${c}|${priority ?? ""}`;
    if (!cache.has(key)) {
      if (isCombo(c)) {
        const weights = comboWeights(c, priority ?? "");
        const rows = await client.segmentImportance.findMany({ where: { contest: { in: weights.map((w) => w.contest) } }, select: { segmentId: true, contest: true, appears: true, score: true, expected: true } });
        const members = weights.map(({ contest, weight }) => {
          const mine = rows.filter((r) => r.contest === contest);
          return { weight, importance: Object.fromEntries(mine.map((r) => [r.segmentId, r.appears ? r.score : null])), expected: Object.fromEntries(mine.map((r) => [r.segmentId, r.expected])) };
        });
        cache.set(key, mergeComboImportance(members));
      } else {
        const rows = await client.segmentImportance.findMany({ where: { contest: c }, select: { segmentId: true, appears: true, score: true } });
        cache.set(key, Object.fromEntries(rows.map((r) => [r.segmentId, r.appears ? r.score : null])));
      }
    }
    const m = cache.get(key)!;
    return Object.keys(m).length ? m : undefined; // banco sem notas: não filtra
  };
}

export async function loadSummarySet(client: PrismaClient): Promise<Set<string>> {
  return new Set((await client.analyticSummary.findMany({ select: { segmentId: true } })).map((s) => s.segmentId));
}

const planInclude = {
  user: { select: { email: true, name: true } },
  subjects: true,
  weeks: { select: { id: true, index: true, startDate: true, targetMinutes: true } },
} as const;

export type SavedPlanRow = NonNullable<Awaited<ReturnType<typeof findSavedPlans>>>[number];

export function findSavedPlans(client: PrismaClient, where: Prisma.PlanWhereInput) {
  return client.plan.findMany({ where, orderBy: { createdAt: "asc" }, include: planInclude });
}

export interface SavedPlanCheck {
  report: VerifyReport;
  request: PlanRequest;
  /** plano antigo, sem params.request: o pedido foi reconstruído */
  rebuilt: boolean;
}

/** Confere um plano gravado (com as atividades já carregadas do banco). */
export async function verifySavedPlan(
  client: PrismaClient,
  p: SavedPlanRow,
  ctx: SavedPlanContext,
  importanceOf: ReturnType<typeof importanceLoader>,
): Promise<SavedPlanCheck> {
  const contest = (p.contest ?? "CBMPE_OFICIAL") as Contest;
  const params = (p.params as Record<string, unknown>) ?? {};
  const startDate = ymd(p.startDate);
  const saved = params.request as PlanRequest | undefined;
  const firstStudy = typeof params.firstStudyDate === "string" ? diffDays(startDate, params.firstStudyDate) : 0;
  const known: Record<string, Known> = {};
  for (const s of p.subjects) {
    const aulas = ((s.diagnostic as Record<string, unknown>)?.aulas ?? {}) as Record<string, number>;
    for (const [id, v] of Object.entries(aulas)) if (v === 1 || v === 2) known[id] = v as Known;
  }
  const rebuilt = !saved;
  const request: PlanRequest =
    saved ?? {
      hoursPerWeek: Number(params.hoursPerWeek ?? 0),
      turbo: Boolean(params.turbo ?? Number(params.turboAulas ?? 0) > 0),
      firstDay: firstStudy,
      contest,
      subjects: p.subjects.map((s) => ({ id: s.subjectId, level: (s.level ?? 1) as Level })),
      known,
      excludedAulas: [],
    };
  const rows = await client.activity.findMany({
    where: { planId: p.id },
    include: { segments: { select: { segmentId: true } }, refs: { include: { refActivity: { select: { key: true } } } } },
  });
  const weekIndex = new Map(p.weeks.map((w) => [w.id, w.index]));
  // atividade dispensada pelo aluno na reprogramação (SKIPPED com rescheduledAt) saiu do plano: não entra na conferência
  const isRemoved = (a: (typeof rows)[number]) => a.status === "SKIPPED" && a.rescheduledAt != null;
  const removed = rows.filter(isRemoved).map((a) => ({ key: a.key, aulaId: a.aulaId }));
  const activities: VerifyActivity[] = rows.filter((a) => !isRemoved(a)).map((a) => ({
    key: a.key,
    type: a.type,
    subjectId: a.subjectId,
    aulaId: a.aulaId,
    minutes: a.plannedMinutes,
    week: weekIndex.get(a.weekId) ?? 0,
    day: a.dayIndex,
    scope: a.scope,
    turbo: a.turbo,
    segmentIds: a.segments.map((s) => s.segmentId),
    refKeys: a.refs.map((r) => r.refActivity.key),
    quizQuestions: a.quizQuestions,
    hasFixRanges: Array.isArray(a.fixRanges) ? a.fixRanges.length > 0 : a.fixRanges != null,
    rescheduled: a.rescheduledAt != null,
  }));
  const vp: VerifyPlan = {
    id: p.id,
    startDate,
    examDate: ymd(p.examDate),
    params: params as VerifyPlan["params"],
    coverage: p.coverage as VerifyPlan["coverage"],
    request,
    contest: p.contest,
    weeks: p.weeks.map((w) => ({ index: w.index, startDate: ymd(w.startDate), targetMinutes: w.targetMinutes })),
    activities,
    removed,
  };
  const report = verifyPlan(vp, { catalog: ctx.catalog, segments: ctx.segments, importance: await importanceOf(contest, request.combo?.priority), summaries: ctx.summaries });
  if (rebuilt) report.warnings.unshift({ code: "SOLICITACAO_RECONSTRUIDA", message: "plano antigo, sem a solicitação original gravada: pedido reconstruído a partir das disciplinas, níveis e anamnese (assuntos desmarcados não são conhecidos)" });
  return { report, request, rebuilt };
}

/** Resumo do relatório gravado em params.check. */
export function checkRecord(report: VerifyReport, extra: Record<string, unknown> = {}) {
  return { checkedAt: new Date().toISOString(), verdict: report.verdict, errors: report.errors.slice(0, 30), warnings: report.warnings.slice(0, 30), stats: report.stats, ...extra };
}
