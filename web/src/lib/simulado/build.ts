import "server-only";
import type { Prisma } from "@/generated/prisma/client";
import { editalItemApplies } from "@/lib/contests";
import { db } from "@/lib/db";
import { contestBancas, REFORCO_CONTESTS } from "@/lib/quiz/banca";
import { hashSeed } from "@/lib/quiz/logic";
import { servableStatuses } from "@/lib/quiz/servable";
import { makeTopicResolver, OTHER_TOPIC } from "@/lib/quiz/topic-map";
import type { SupportedSimuladoContest } from "@/lib/simulado-rules";
import { groupBySupport, newLedger, pickForSubject, type Level, type PoolQuestion } from "./blueprint";
import { examConfig, examSubjects, type ForeignLang } from "./score";

export interface BlueprintSeat { questionId: string; subjectId: string; topicId: string; difficulty: number }
export interface Blueprint {
  level: Level;
  seats: BlueprintSeat[];
  /** peso (questões esperadas) de cada assunto do edital, usado nos insights */
  topics: Record<string, { subjectId: string; title: string; weight: number }>;
}

export type BuildResult =
  | { ok: true; blueprint: Blueprint }
  | { ok: false; missing: { name: string; required: number; available: number }[] };

/** Monta a prova: mesma quantidade por disciplina do edital, repartida pelos assuntos e pela mistura do nível. */
export async function buildSimulado(input: {
  userId: string;
  contest: SupportedSimuladoContest;
  level: Level;
  foreignLang: ForeignLang;
  seed: string;
}): Promise<BuildResult> {
  const { userId, contest, level, foreignLang, seed } = input;
  const statuses = servableStatuses();

  // consultas em sequência: o Postgres embutido de desenvolvimento não aguenta muitas em paralelo
  const items = await db.editalItem.findMany({
    orderBy: { sortOrder: "asc" },
    select: { id: true, subjectId: true, code: true, title: true, aulaIds: true, onlyContests: true, excludeContests: true },
  });
  const topicItems = items.map((i) => ({ ...i, aulaIds: (i.aulaIds as string[]) ?? [] }));
  const resolve = makeTopicResolver(topicItems, contest);
  const importance = await db.segmentImportance.findMany({ where: { contest, appears: true }, select: { segmentId: true, expected: true } });
  const inEdital = new Set(importance.map((r) => r.segmentId));
  const coveredSubjects = new Set(importance.map((r) => r.segmentId.split("/")[0]));

  // peso de cada assunto: as questões esperadas dos trechos das suas aulas (divididas se a aula vale para vários)
  const applicable = topicItems.filter((i) => editalItemApplies(i, contest));
  const weights = new Map<string, number>();
  for (const row of importance) {
    const aulaId = row.segmentId.split("/").slice(0, 2).join("/");
    const owners = applicable.filter((i) => i.aulaIds.includes(aulaId));
    for (const o of owners) weights.set(o.id, (weights.get(o.id) ?? 0) + row.expected / owners.length);
  }

  const history = await db.quizAnswer.findMany({
    where: { session: { userId } },
    select: { questionId: true, chosenLabel: true, session: { select: { kind: true } } },
  });
  const seen = new Set(history.filter((h) => h.chosenLabel !== null).map((h) => h.questionId));
  const used = new Set(history.filter((h) => h.session.kind === "SIMULADO").map((h) => h.questionId));

  const ledger = newLedger();
  const seats: BlueprintSeat[] = [];
  const missing: { name: string; required: number; available: number }[] = [];
  const bancas = contestBancas(contest);

  for (const rule of examSubjects(contest, foreignLang)) {
    const base: Prisma.QuestionWhereInput = { subjectId: rule.subjectId, status: { in: statuses }, kind: "MULTIPLA_ESCOLHA" };
    const select = { id: true, segmentId: true, subjectId: true, aulaId: true, editalItemId: true, difficulty: true } as const;
    const own = await db.question.findMany({ where: { ...base, banca: { in: bancas } }, select });
    const extra = REFORCO_CONTESTS.includes(contest)
      ? await db.question.findMany({ where: { ...base, banca: { notIn: bancas } }, select })
      : [];
    const commented = new Set(
      (await db.question.findMany({ where: { ...base, explanation: { not: "" } }, select: { id: true } })).map((q) => q.id),
    );
    // questão de trecho que o edital deste concurso não cobra fica fora
    const covered = coveredSubjects.has(rule.subjectId);
    const toPool = (list: typeof own, reinforcement: boolean): PoolQuestion[] =>
      list
        .filter((q) => !covered || inEdital.has(q.segmentId))
        .map((q) => ({
          id: q.id,
          topicId: resolve(q),
          difficulty: q.difficulty,
          commented: commented.has(q.id),
          seen: seen.has(q.id),
          usedInSimulado: used.has(q.id),
          reinforcement,
        }));
    const pool = [...toPool(own, false), ...toPool(extra, true)];

    const picked = pickForSubject({ count: rule.count, level, topicWeights: weights, pool, ledger, seed: hashSeed(`${seed}:${rule.subjectId}`) });
    if (picked.length < rule.count) {
      missing.push({ name: rule.name, required: rule.count, available: picked.length });
      continue;
    }
    const supports = await db.question.findMany({ where: { id: { in: picked.map((p) => p.id) } }, select: { id: true, support: true } });
    const supportOf = new Map(supports.map((s) => [s.id, s.support]));
    for (const p of groupBySupport(picked, (x) => supportOf.get(x.id) ?? null)) {
      seats.push({ questionId: p.id, subjectId: rule.subjectId, topicId: p.topicId, difficulty: p.difficulty });
    }
  }

  if (missing.length || seats.length !== examConfig(contest).totalQuestions) return { ok: false, missing };

  const byId = new Map(items.map((i) => [i.id, i]));
  const topics: Blueprint["topics"] = {};
  for (const s of seats) {
    const item = byId.get(s.topicId);
    const key = item ? s.topicId : `${s.subjectId}:${OTHER_TOPIC}`;
    s.topicId = key;
    topics[key] = { subjectId: s.subjectId, title: item ? `${item.code}. ${item.title}` : "Outros assuntos", weight: item ? (weights.get(item.id) ?? 0) : 0 };
  }
  return { ok: true, blueprint: { level, seats, topics } };
}
