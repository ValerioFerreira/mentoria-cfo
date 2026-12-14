// Integração com Postgres real (schema `vitest_simulado`): entrega do simulado, correção da objetiva, estado "em
// correção", redação em branco, tempo esgotado, idempotência, cota semanal única e sigilo das respostas.
import { randomUUID } from "node:crypto";
import { afterAll, beforeAll, beforeEach, describe, expect, it, vi } from "vitest";
import { hasTestDb, makeTestClient } from "@/lib/commerce/test-support";
import { closeExpiredSimulados, closeSimulado, SUBMIT_GRACE_SECONDS } from "./close";
import { quotaKey, simuladoWeekStart } from "./week";
import { releasedSessionWhere } from "./release";

const SCHEMA = "vitest_simulado";
vi.mock("server-only", () => ({}));

describe.skipIf(!hasTestDb)("entrega do simulado", { timeout: 60_000 }, () => {
  const db = makeTestClient(SCHEMA);
  const qids: string[] = [];

  beforeAll(async () => {
    await db.$executeRawUnsafe(`TRUNCATE "${SCHEMA}"."QuizAnswer", "${SCHEMA}"."QuizSession", "${SCHEMA}"."Simulado", "${SCHEMA}"."SimuladoEssay", "${SCHEMA}"."EssayPrompt", "${SCHEMA}"."QuestionOption", "${SCHEMA}"."Question", "${SCHEMA}"."Segment", "${SCHEMA}"."Aula", "${SCHEMA}"."Subject", "${SCHEMA}"."User" CASCADE`);
    await db.subject.create({ data: { id: "s", name: "S", block: "I", examQuestions: 10, sortOrder: 1 } });
    await db.aula.create({
      data: { id: "s/a00", subjectId: "s", number: 0, title: "A", shortTitle: "A", totalPages: 1, theoryPages: 1, segmentCount: 1, commentedRuns: [], practiceLinks: [] },
    });
    await db.segment.create({ data: { id: "s/a00/s01", aulaId: "s/a00", sortOrder: 1, startPage: 1, endPage: 1, pages: 1, load: 1, topicsCovered: [] } });
    for (let i = 1; i <= 4; i++) {
      const id = `q${i}`;
      qids.push(id);
      await db.question.create({
        data: {
          id, subjectId: "s", aulaId: "s/a00", segmentId: "s/a00/s01", statement: `Questão ${i}`, explanation: "x", pattern: "p", status: "APPROVED",
          options: { create: ["A", "B", "C"].map((label) => ({ label, text: label, isCorrect: label === "A" })) },
        },
      });
    }
    await db.essayPrompt.create({ data: { id: "tema", style: "AOCP_DISSERTACAO", title: "Tema", motivatingTexts: [], command: "Redija", status: "APPROVED" } });
  });
  afterAll(async () => {
    await db.$disconnect();
  });
  beforeEach(async () => {
    await db.$executeRawUnsafe(`TRUNCATE "${SCHEMA}"."QuizAnswer", "${SCHEMA}"."QuizSession", "${SCHEMA}"."Simulado", "${SCHEMA}"."SimuladoEssay", "${SCHEMA}"."User" CASCADE`);
  });

  async function makeSimulado(opts: { userId?: string; withEssay?: boolean; essayText?: string; startedAt?: Date; chosen?: (string | null)[]; extra?: boolean; paid?: boolean } = {}) {
    const user = opts.userId ? { id: opts.userId } : await db.user.create({ data: { email: `${randomUUID()}@x.com`, passwordHash: "x" } });
    const id = randomUUID();
    const chosen = opts.chosen ?? ["A", "B", null, "A"];
    await db.quizSession.create({
      data: {
        id, userId: user.id, kind: "SIMULADO", contest: "CBMPE_OFICIAL", limitSeconds: 3600, total: 4, startedAt: opts.startedAt ?? new Date(),
        answers: { create: qids.map((q, i) => ({ questionId: q, position: i + 1, chosenLabel: chosen[i] })) },
        simulado: {
          create: {
            userId: user.id, contest: "CBMPE_OFICIAL", level: "MEDIO", weekStart: new Date(`${simuladoWeekStart()}T00:00:00Z`), quotaKey: opts.extra ? null : quotaKey(user.id), blueprint: {},
            extra: !!opts.extra, correctionPaidAt: opts.paid ? new Date() : null,
            ...(opts.withEssay ? { essay: { create: { promptId: "tema", maxScore: 30, text: opts.essayText ?? "" } } } : {}),
          },
        },
      },
    });
    return { id, userId: user.id };
  }

  it("corrige a objetiva e libera na hora quando a prova não tem redação", async () => {
    const { id } = await makeSimulado();
    expect(await closeSimulado(db, id)).toBe(true);
    const s = await db.simulado.findUniqueOrThrow({ where: { id }, include: { session: { include: { answers: { orderBy: { position: "asc" } } } } } });
    expect(s.status).toBe("CORRIGIDO");
    expect(s.releasedAt).not.toBeNull();
    expect(s.session.score).toBe(2);
    expect(s.session.answers.map((a) => a.isCorrect)).toEqual([true, false, false, true]);
  });

  it("com redação escrita fica em correção, com prazo, e nada é liberado", async () => {
    const { id } = await makeSimulado({ withEssay: true, essayText: "Texto da redação.\n\nSegundo parágrafo." });
    await closeSimulado(db, id);
    const s = await db.simulado.findUniqueOrThrow({ where: { id }, include: { essay: true } });
    expect(s.status).toBe("EM_CORRECAO");
    expect(s.releasedAt).toBeNull();
    expect(s.dueAt!.getTime()).toBeGreaterThan(s.submittedAt!.getTime() + 72 * 3_600_000 - 1);
    expect(s.essay!.lineCount).toBe(2);
    expect(s.essay!.textHash).toMatch(/^[0-9a-f]{64}$/);
    expect(s.essay!.score).toBeNull();
  });

  it("folha em branco recebe zero e libera o resultado", async () => {
    const { id } = await makeSimulado({ withEssay: true, essayText: "  \n\n " });
    await closeSimulado(db, id);
    const s = await db.simulado.findUniqueOrThrow({ where: { id }, include: { essay: true } });
    expect(s.status).toBe("CORRIGIDO");
    expect(s.essay!.score).toBe(0);
    expect(s.releasedAt).not.toBeNull();
  });

  it("simulado extra sem a correção paga libera o resultado com a redação sem correção", async () => {
    const { id } = await makeSimulado({ withEssay: true, essayText: "Texto da redação.", extra: true });
    await closeSimulado(db, id);
    const s = await db.simulado.findUniqueOrThrow({ where: { id }, include: { essay: true } });
    expect(s.status).toBe("CORRIGIDO");
    expect(s.releasedAt).not.toBeNull();
    expect(s.essay!.score).toBe(0);
    expect((s.essay!.correction as { notaZero: string }).notaZero).toMatch(/não foi paga/);
  });

  it("simulado extra com a correção paga vai para a correção", async () => {
    const { id } = await makeSimulado({ withEssay: true, essayText: "Texto da redação.", extra: true, paid: true });
    await closeSimulado(db, id);
    const s = await db.simulado.findUniqueOrThrow({ where: { id }, include: { essay: true } });
    expect(s.status).toBe("EM_CORRECAO");
    expect(s.essay!.score).toBeNull();
  });

  it("o simulado extra não ocupa a cota da semana", async () => {
    const first = await makeSimulado();
    await expect(makeSimulado({ userId: first.userId, extra: true })).resolves.toBeTruthy();
  });

  it("entregar duas vezes não duplica nada", async () => {
    const { id } = await makeSimulado();
    const [a, b] = await Promise.all([closeSimulado(db, id), closeSimulado(db, id)]);
    expect([a, b].filter(Boolean)).toHaveLength(1);
    expect(await closeSimulado(db, id)).toBe(false);
    expect(await db.timeLog.count({ where: { note: "Simulado" } })).toBe(1);
  });

  it("tempo esgotado entrega pelo fim da prova, marcado como automático", async () => {
    const started = new Date(Date.now() - 2 * 3600_000);
    const { id } = await makeSimulado({ startedAt: started });
    expect(await closeExpiredSimulados(db)).toBe(1);
    const s = await db.quizSession.findUniqueOrThrow({ where: { id } });
    expect(s.autoSubmitted).toBe(true);
    expect(s.finishedAt!.getTime()).toBe(started.getTime() + 3600_000);
  });

  it("não encerra quem ainda está dentro do tempo (nem da folga de envio)", async () => {
    // terminou há 10 s: ainda dentro da folga de envio
    await makeSimulado({ startedAt: new Date(Date.now() - 3600_000 - (SUBMIT_GRACE_SECONDS - 20) * 1000) });
    await makeSimulado();
    expect(await closeExpiredSimulados(db)).toBe(0);
  });

  it("a cota semanal é única por aluno", async () => {
    const first = await makeSimulado();
    await expect(makeSimulado({ userId: first.userId })).rejects.toMatchObject({ code: "P2002" });
  });

  it("o sigilo esconde o simulado até a liberação", async () => {
    const { id } = await makeSimulado({ withEssay: true, essayText: "Texto." });
    await closeSimulado(db, id);
    const visible = () => db.quizSession.count({ where: { id, ...releasedSessionWhere } });
    expect(await visible()).toBe(0);
    await db.simulado.update({ where: { id }, data: { releasedAt: new Date(), status: "CORRIGIDO" } });
    expect(await visible()).toBe(1);
  });
});
