"use server";

import { revalidatePath } from "next/cache";
import { redirect } from "next/navigation";
import { z } from "zod";
import { requireUser } from "@/lib/auth/dal";
import { db } from "@/lib/db";
import { getSimuladoOptions } from "@/lib/data/simulados";
import { hashSeed } from "@/lib/quiz/logic";
import type { SupportedSimuladoContest } from "@/lib/simulado-rules";
import { canUserAccessCoreFeatures } from "@/lib/system-settings";
import { LEVEL_NAMES, LEVELS } from "./blueprint";
import { buildSimulado } from "./build";
import { closeExpiredSimulados, closeSimulado, SUBMIT_GRACE_SECONDS } from "./close";
import { wrapEssay } from "./essay-lines";
import { simuladosEnabled } from "./flags";
import { extraCorrectionPrice, needsCorrectionPayment } from "./extra";
import { CorrectionChargeError, checkCorrectionPaid, markCorrectionPaid, startCorrectionPix, type CorrectionPixView } from "./correction-charge";
import { isTestUser } from "@/lib/test-user";
import { examConfig, hasForeignLanguage } from "./score";
import { quotaKey, simuladoWeekStart } from "./week";

const UNAVAILABLE = "Os simulados ainda não estão disponíveis.";

const StartInput = z.object({
  contest: z.string(),
  level: z.enum(["FACIL", "MEDIO", "DIFICIL"]),
  foreignLang: z.enum(["lingua-inglesa", "lingua-espanhola"]),
  /** o aluno já fez o da semana e aceitou fazer um extra (correção da redação paga à parte) */
  extra: z.boolean().optional(),
});

/** Tema aprovado do estilo que o aluno ainda não fez (ou o que ele fez há mais tempo). */
async function pickEssayPrompt(userId: string, style: "AOCP_DISSERTACAO" | "CEBRASPE_REDACAO", seed: string): Promise<string | null> {
  const prompts = await db.essayPrompt.findMany({ where: { style, status: "APPROVED" }, orderBy: { id: "asc" }, select: { id: true } });
  if (!prompts.length) return null;
  const done = await db.simuladoEssay.findMany({
    where: { simulado: { userId } },
    orderBy: { simulado: { createdAt: "asc" } },
    select: { promptId: true },
  });
  const doneIds = done.map((d) => d.promptId);
  const fresh = prompts.filter((p) => !doneIds.includes(p.id));
  if (fresh.length) return fresh[hashSeed(seed) % fresh.length].id;
  return doneIds.find((id) => prompts.some((p) => p.id === id)) ?? prompts[0].id;
}

export async function startSimulado(raw: z.input<typeof StartInput>): Promise<{ error: string } | never> {
  const user = await requireUser();
  if (!simuladosEnabled()) return { error: UNAVAILABLE };
  if (!(await canUserAccessCoreFeatures(user.role, user.id))) return { error: "Os simulados são liberados junto com o seu plano." };
  const parsed = StartInput.safeParse(raw);
  if (!parsed.success || !LEVELS.includes(parsed.data.level)) return { error: "Pedido inválido." };
  const { level, foreignLang } = parsed.data;

  const options = await getSimuladoOptions(user);
  if (!options.contests.includes(parsed.data.contest as SupportedSimuladoContest)) return { error: "Este concurso não faz parte do seu plano." };
  const contest = parsed.data.contest as SupportedSimuladoContest;

  await closeExpiredSimulados(db, user.id);
  const running = await db.simulado.findFirst({ where: { userId: user.id, status: "EM_ANDAMENTO" }, select: { id: true } });
  if (running) redirect(`/simulados/${running.id}`);

  const isAdmin = user.role === "ADMIN";
  const weekStart = simuladoWeekStart();
  let key = isAdmin ? null : quotaKey(user.id);
  // o da semana já foi feito: só segue como extra, com o aviso aceito na tela (correção da redação paga à parte)
  const extra = !!key && !!(await db.simulado.findUnique({ where: { quotaKey: key }, select: { id: true } }));
  if (extra && !parsed.data.extra) return { error: "Você já fez o simulado desta semana. Confirme o simulado extra para continuar." };
  if (extra) key = null;

  const id = crypto.randomUUID();
  const config = examConfig(contest);
  const promptId = config.essay ? await pickEssayPrompt(user.id, config.essay.style, id) : null;
  if (config.essay && !promptId) return { error: "Os temas de redação desta prova ainda estão em preparação." };

  const built = await buildSimulado({ userId: user.id, contest, level, foreignLang, seed: id });
  if (!built.ok) {
    const list = built.missing.map((m) => `${m.name} (${m.available} de ${m.required})`).join(", ");
    return { error: `Ainda não há questões suficientes para montar a prova completa: ${list}.` };
  }

  try {
    await db.quizSession.create({
      data: {
        id,
        userId: user.id,
        kind: "SIMULADO",
        contest,
        title: `Simulado ${config.title} · nível ${LEVEL_NAMES[level].toLowerCase()}`,
        limitSeconds: config.durationSeconds,
        total: built.blueprint.seats.length,
        answers: { create: built.blueprint.seats.map((s, i) => ({ questionId: s.questionId, position: i + 1 })) },
        simulado: {
          create: {
            userId: user.id,
            contest,
            planContest: options.planContest === contest ? null : options.planContest,
            level,
            foreignLang: hasForeignLanguage(contest) ? foreignLang : null,
            weekStart: new Date(`${weekStart}T00:00:00Z`),
            quotaKey: key,
            extra,
            blueprint: built.blueprint as unknown as object,
            ...(promptId && config.essay ? { essay: { create: { promptId, maxScore: config.essay.maxScore } } } : {}),
          },
        },
      },
    });
  } catch (e) {
    if ((e as { code?: string }).code === "P2002") return { error: "Você já tem o simulado desta semana." };
    throw e;
  }
  revalidatePath("/simulados");
  redirect(`/simulados/${id}`);
}

/** Sessão de simulado em andamento e ainda dentro do tempo. */
async function openSession(userId: string, sessionId: string) {
  const s = await db.quizSession.findFirst({
    where: { id: sessionId, userId, kind: "SIMULADO" },
    select: { id: true, startedAt: true, limitSeconds: true, finishedAt: true },
  });
  if (!s) return { error: "Simulado não encontrado." } as const;
  if (s.finishedAt) return { error: "Este simulado já foi entregue." } as const;
  if (Date.now() > s.startedAt.getTime() + (s.limitSeconds + SUBMIT_GRACE_SECONDS) * 1000) return { error: "Tempo de prova esgotado." } as const;
  return { session: s } as const;
}

export type SaveResult = { ok: true } | { ok: false; error: string };

/** Grava a marcação. Não grava nem devolve acerto: o gabarito só é aplicado na entrega. */
export async function saveSimuladoAnswer(input: { sessionId: string; position: number; chosenLabel: string | null; flagged: boolean }): Promise<SaveResult> {
  const user = await requireUser();
  const open = await openSession(user.id, input.sessionId);
  if ("error" in open) return { ok: false, error: open.error! };
  const label = input.chosenLabel && /^[A-E]$/.test(input.chosenLabel) ? input.chosenLabel : null;
  const done = await db.quizAnswer.updateMany({
    where: { sessionId: input.sessionId, position: input.position },
    data: { chosenLabel: label, flagged: !!input.flagged, answeredAt: label ? new Date() : null },
  });
  return done.count ? { ok: true } : { ok: false, error: "Questão não encontrada." };
}

const MAX_ESSAY_CHARS = 8000;

export async function saveSimuladoEssay(input: { sessionId: string; text: string; draft: string }): Promise<SaveResult> {
  const user = await requireUser();
  const open = await openSession(user.id, input.sessionId);
  if ("error" in open) return { ok: false, error: open.error! };
  const text = String(input.text).slice(0, MAX_ESSAY_CHARS);
  const done = await db.simuladoEssay.updateMany({
    where: { simuladoId: input.sessionId },
    data: { text, draft: String(input.draft).slice(0, MAX_ESSAY_CHARS), lineCount: wrapEssay(text).length },
  });
  return done.count ? { ok: true } : { ok: false, error: "Esta prova não tem redação." };
}

export type FinishResult = SaveResult | { ok: false; error: string; paymentRequired: true };

/**
 * Entrega a prova. Num simulado extra com redação escrita, só entrega com a correção paga ou com `withoutEssay` (o aluno
 * escolheu entregar sem a correção: a redação fica sem nota).
 */
export async function finishSimulado(sessionId: string, opts: { withoutEssay?: boolean } = {}): Promise<FinishResult> {
  const user = await requireUser();
  const owned = await db.quizSession.findFirst({
    where: { id: sessionId, userId: user.id, kind: "SIMULADO" },
    select: { id: true, finishedAt: true, simulado: { select: { extra: true, correctionPaidAt: true, essay: { select: { text: true } } } } },
  });
  if (!owned?.simulado) return { ok: false, error: "Simulado não encontrado." };
  const lines = owned.simulado.essay ? wrapEssay(owned.simulado.essay.text).length : 0;
  if (!owned.finishedAt && !opts.withoutEssay && needsCorrectionPayment(owned.simulado, lines)) {
    return { ok: false, error: `A correção da redação deste simulado extra custa ${extraCorrectionPrice()}.`, paymentRequired: true };
  }
  await closeSimulado(db, sessionId);
  revalidatePath("/", "layout");
  return { ok: true };
}

/** O aluno abriu o resultado liberado: some o aviso do menu. */
export async function markSimuladoSeen(id: string): Promise<void> {
  const user = await requireUser();
  const done = await db.simulado.updateMany({
    where: { id, userId: user.id, releasedAt: { not: null }, resultSeenAt: null },
    data: { resultSeenAt: new Date() },
  });
  if (done.count) revalidatePath("/", "layout");
}

/** Gera o Pix da correção de redação de um simulado extra. */
export async function startCorrectionPayment(simuladoId: string): Promise<{ ok: true; pix: CorrectionPixView } | { ok: false; error: string }> {
  const user = await requireUser();
  try {
    return { ok: true, pix: await startCorrectionPix(user.id, simuladoId) };
  } catch (e) {
    if (e instanceof CorrectionChargeError) return { ok: false, error: e.message };
    console.error("[simulado-correcao] falha ao gerar o Pix", e instanceof Error ? e.message : "erro desconhecido");
    return { ok: false, error: "Não foi possível gerar o Pix agora. Tente novamente em instantes." };
  }
}

/** Confere se a correção do simulado extra já foi paga (consulta o Mercado Pago). */
export async function checkCorrectionPayment(simuladoId: string): Promise<boolean> {
  const user = await requireUser();
  return checkCorrectionPaid(user.id, simuladoId);
}

/** Só no ambiente local, para o usuário de teste: dá a correção como paga sem cobrança real. */
export async function simulateCorrectionPaymentForTest(simuladoId: string): Promise<boolean> {
  const user = await requireUser();
  if (!isTestUser(user.email)) return false;
  const s = await db.simulado.findFirst({ where: { id: simuladoId, userId: user.id, extra: true }, select: { id: true } });
  if (!s) return false;
  await markCorrectionPaid(s.id, null, { test: "usuário de teste local" });
  return true;
}
