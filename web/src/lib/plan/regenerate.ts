import "server-only";
import { db } from "@/lib/db";
import { loadPlannerData } from "@/lib/data/planner-data";
import { loadContestPlanData } from "@/lib/data/contest-data";
import { buildPlanInput } from "./plan-input";
import { getUserContest } from "@/lib/user-contest";
import { bandOf, dayIndexOf, generatePlan, mondayOf } from "@/lib/planner";
import { todayISO } from "@/lib/plan-time";
import { savePlan } from "@/lib/plan/persist";
import type { Contest } from "@/generated/prisma/client";
import type { Known, Level, PlanInput, PlanResult } from "@/lib/planner/types";

export interface RegenerateResult {
  success: boolean;
  message: string;
  planId?: string;
  version?: number;
  /** só com `dryRun`: o plano que seria gravado */
  preview?: { input: PlanInput; result: PlanResult };
}

export interface RegenerateOptions {
  activate?: boolean;
  nextCycle?: boolean;
  /** correção de edital: disciplinas que saem do plano e que entram (com o nível; sem anamnese) */
  editSubjects?: { remove?: string[]; add?: { id: string; level: Level }[] };
  /** data da prova a usar no lugar da gravada no plano (AAAA-MM-DD) */
  examDate?: string;
  /** monta o plano e devolve em `preview`, sem gravar nada */
  dryRun?: boolean;
}

/**
 * Reconstrói um planejamento existente nos moldes e regras atuais do sistema,
 * aproveitando integralmente as escolhas e respostas de anamnese fornecidas pelo aluno:
 * - Disciplinas e seus níveis de domínio
 * - Horas semanais de estudo e banca/concurso
 * - Respostas de anamnese por aula (1 = já estudei, 2 = domino)
 * - Modo Turbo e língua estrangeira
 * - Regras novas: importância no concurso, resumos analíticos, ciclo de intercalação e fixação
 */
export async function regeneratePlanForUser(
  userEmailOrPlanId: string,
  options?: RegenerateOptions
): Promise<RegenerateResult> {
  const isEmail = userEmailOrPlanId.includes("@");

  const plan = isEmail
    ? await db.plan.findFirst({
        where: {
          user: { email: userEmailOrPlanId.toLowerCase().trim() },
          status: { in: ["PENDING_ANALYSIS", "ACTIVE"] },
        },
        orderBy: { version: "desc" },
        include: {
          user: { include: { profile: true } },
          subjects: true,
        },
      })
    : await db.plan.findUnique({
        where: { id: userEmailOrPlanId },
        include: {
          user: { include: { profile: true } },
          subjects: true,
        },
      });

  if (!plan) {
    return {
      success: false,
      message: `Nenhum planejamento pendente ou ativo encontrado para "${userEmailOrPlanId}".`,
    };
  }

  const user = plan.user;
  const userEmail = user.email;

  // 1. Concurso alvo
  const contest: Contest = plan.contest ?? (await getUserContest(userEmail));

  // 2. Horas por semana e perfil
  const params = (plan.params as Record<string, unknown>) ?? {};
  const hoursPerWeek =
    (params.hoursPerWeek as number) ?? user.profile?.hoursPerWeek ?? 20;

  // 3. Disciplinas e níveis (com a correção de edital, se pedida)
  const removed = new Set(options?.editSubjects?.remove ?? []);
  const keptSubjects = plan.subjects.filter((s) => !removed.has(s.subjectId));
  const subjects: { id: string; level: Level }[] = keptSubjects.map((s) => ({
    id: s.subjectId,
    level: (s.level ?? 1) as Level,
  }));
  for (const add of options?.editSubjects?.add ?? []) {
    if (!subjects.some((s) => s.id === add.id)) subjects.push({ id: add.id, level: add.level });
  }

  if (subjects.length === 0) {
    return {
      success: false,
      message: "O planejamento anterior não possui disciplinas selecionadas.",
    };
  }

  // 4. Anamnese (aulas conhecidas e dominadas)
  const known: Record<string, Known> = {};
  const diagnostics: Record<string, unknown> = {};

  for (const s of keptSubjects) {
    const diag = (s.diagnostic as Record<string, unknown>) ?? {};
    diagnostics[s.subjectId] = diag;
    const aulas = diag.aulas as Record<string, number> | undefined;
    if (aulas && typeof aulas === "object") {
      for (const [aulaId, val] of Object.entries(aulas)) {
        if (val === 1 || val === 2) {
          known[aulaId] = val as Known;
        }
      }
    }
  }

  // 5. Data de início e prova
  const today = todayISO();
  const originalStartStr = plan.startDate.toISOString().slice(0, 10);
  // Ciclo do edital (concurso sem data de prova): com a data cadastrada, o plano passa a ir até a prova; sem ela,
  // continua em ciclo (o seguinte, quando o anterior terminou)
  const prevCycle = typeof params.cycle === "number" ? params.cycle : null;
  const contestDate =
    (await db.contestSetting.findUnique({ where: { contest }, select: { examDate: true } }))?.examDate?.toISOString().slice(0, 10) ?? null;
  const cycle = prevCycle && !contestDate ? (options?.nextCycle ? prevCycle + 1 : prevCycle) : undefined;
  const examDateStr =
    options?.examDate ?? (prevCycle && contestDate ? contestDate : plan.examDate.toISOString().slice(0, 10));

  // Se a data de início original já passou, inicia na data atual para não perder semanas
  const effectiveStart = originalStartStr < today ? today : originalStartStr;
  const startDate = mondayOf(effectiveStart);
  const firstDay = dayIndexOf(effectiveStart);

  // 6. Modo Turbo e Língua Estrangeira
  const savedRequest = (params.request as { turbo?: boolean; excludedAulas?: string[]; combo?: { priority?: string } } | undefined) ?? undefined;
  const turbo = Boolean(savedRequest?.turbo ?? params.turbo ?? false);
  const foreignLanguage =
    user.profile?.foreignLanguage ??
    (subjects.some((s) => s.id === "lingua-inglesa")
      ? "EN"
      : subjects.some((s) => s.id === "lingua-espanhola")
      ? "ES"
      : null);

  // 7. Carrega dados estruturais atualizados do catálogo e do concurso
  const data = await loadPlannerData();
  const contestData = await loadContestPlanData(contest, savedRequest?.combo?.priority);

  // 8. Monta a entrada para o gerador de plano atual
  const planInput: PlanInput = buildPlanInput({
    data,
    contest,
    contestData,
    startDate,
    firstDay,
    examDate: examDateStr,
    hoursPerWeek,
    subjects,
    known,
    excludedAulas: savedRequest?.excludedAulas ?? [],
    turbo,
    ...(cycle ? { cycle } : {}),
  });

  // 9. Gera o novo plano com todas as regras atualizadas
  const result = generatePlan(planInput);
  if (options?.dryRun) {
    return { success: true, message: "Simulação: nada foi gravado.", preview: { input: planInput, result } };
  }

  // 10. Persiste o novo plano arquivando o anterior
  // aprovação automática (07/12/2026): não há mais revisão manual, o plano refeito já nasce liberado
  // (`activate` fica na assinatura por compatibilidade com quem chama)
  const targetStatus = "ACTIVE" as const;
  const newPlanId = await savePlan({
    userId: user.id,
    input: planInput,
    result,
    diagnostics,
    foreignLanguage,
    hoursBand:
      bandOf(hoursPerWeek) === "LEVE"
        ? "LEVE"
        : bandOf(hoursPerWeek) === "MODERADO"
        ? "MODERADO"
        : "AVANCADO",
    status: targetStatus,
  });

  return {
    success: true,
    planId: newPlanId,
    version: plan.version + 1,
    message: `Planejamento de ${user.name ?? user.email} re-elaborado com sucesso nas regras novas (Versão ${
      plan.version + 1
    }, status: ${targetStatus}).`,
  };
}
