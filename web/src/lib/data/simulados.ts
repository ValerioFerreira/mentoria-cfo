import "server-only";
import type { Contest, Role } from "@/generated/prisma/client";
import { comboMembers, isCombo } from "@/lib/combos";
import { db } from "@/lib/db";
import { EXAM_CONFIGS, type SupportedSimuladoContest } from "@/lib/simulado-rules";
import { closeExpiredSimulados } from "@/lib/simulado/close";
import type { ForeignLang } from "@/lib/simulado/score";
import { scoreSimulado } from "@/lib/simulado/score";
import { nextSimuladoSaturday, quotaKey } from "@/lib/simulado/week";
import { getUserContest } from "@/lib/user-contest";

export interface SimuladoOptions {
  /** concurso do plano (pode ser um combo) */
  planContest: Contest;
  /** provas que o aluno pode simular */
  contests: SupportedSimuladoContest[];
}

/** No combo o aluno escolhe uma das duas provas; fora dele, a prova é a do concurso que ele estuda. Admin vê todas. */
export async function getSimuladoOptions(user: { id: string; email: string; role: Role }): Promise<SimuladoOptions> {
  const plan = await db.plan.findFirst({
    where: { userId: user.id, status: { in: ["ACTIVE", "PENDING_ANALYSIS"] } },
    orderBy: { createdAt: "desc" },
    select: { contest: true },
  });
  const planContest = plan?.contest ?? (await getUserContest(user.email));
  const mine = comboMembers(planContest).filter((c): c is SupportedSimuladoContest => c in EXAM_CONFIGS);
  if (user.role !== "ADMIN") return { planContest, contests: mine };
  const all = Object.keys(EXAM_CONFIGS) as SupportedSimuladoContest[];
  return { planContest, contests: [...mine, ...all.filter((c) => !mine.includes(c))] };
}

export { isCombo };

export interface SimuladoSummary {
  id: string;
  title: string;
  contest: Contest;
  createdAt: Date;
  status: "EM_ANDAMENTO" | "EM_CORRECAO" | "CORRIGIDO";
  endsAt: Date;
  dueAt: Date | null;
  unseen: boolean;
  /** só depois de liberado */
  result: { correct: number; total: number; percent: number; essay: { score: number; max: number } | null; passed: boolean | null } | null;
}

export interface SimuladoHome {
  options: SimuladoOptions;
  foreignLang: ForeignLang;
  running: SimuladoSummary | null;
  /** true quando o simulado desta semana já foi usado */
  weekUsed: boolean;
  nextSaturday: string;
  list: SimuladoSummary[];
}

export async function getSimuladoHome(user: { id: string; email: string; role: Role }): Promise<SimuladoHome> {
  await closeExpiredSimulados(db, user.id);
  const options = await getSimuladoOptions(user);
  const profile = await db.profile.findUnique({ where: { userId: user.id }, select: { foreignLanguage: true } });
  const rows = await db.simulado.findMany({
    where: { userId: user.id },
    orderBy: { createdAt: "desc" },
    include: {
      essay: { select: { score: true, maxScore: true } },
      session: {
        select: {
          title: true, startedAt: true, limitSeconds: true,
          answers: { select: { isCorrect: true, question: { select: { subjectId: true } } } },
        },
      },
    },
  });
  const list = rows.map((r): SimuladoSummary => {
    const released = r.releasedAt !== null;
    const sc = released
      ? scoreSimulado(r.contest, r.session.answers.map((a) => ({ subjectId: a.question.subjectId, correct: a.isCorrect === true })), r.essay?.score)
      : null;
    return {
      id: r.id,
      title: r.session.title ?? "Simulado",
      contest: r.contest,
      createdAt: r.createdAt,
      status: r.status,
      endsAt: new Date(r.session.startedAt.getTime() + r.session.limitSeconds * 1000),
      dueAt: r.dueAt,
      unseen: released && r.status === "CORRIGIDO" && r.resultSeenAt === null,
      result: sc && {
        correct: sc.correct,
        total: sc.total,
        percent: sc.percent,
        essay: sc.essay && sc.essay.score !== null ? { score: sc.essay.score, max: sc.essay.max } : null,
        passed: sc.passed,
      },
    };
  });
  const key = quotaKey(user.id);
  return {
    options,
    foreignLang: profile?.foreignLanguage === "ES" ? "lingua-espanhola" : "lingua-inglesa",
    running: list.find((s) => s.status === "EM_ANDAMENTO") ?? null,
    weekUsed: user.role !== "ADMIN" && rows.some((r) => r.quotaKey === key),
    nextSaturday: nextSimuladoSaturday(),
    list,
  };
}

/** Há resultado liberado que o aluno ainda não abriu (ponto no menu). */
export async function hasUnseenSimuladoResult(userId: string): Promise<boolean> {
  const r = await db.simulado.findFirst({
    where: { userId, status: "CORRIGIDO", releasedAt: { not: null }, resultSeenAt: null },
    select: { id: true },
  });
  return !!r;
}
