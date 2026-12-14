// Entrega do simulado (manual, por tempo esgotado ou pelo script do corretor). Recebe o cliente do banco para servir
// tanto o site quanto os scripts.
import { createHash } from "node:crypto";
import type { PrismaClient } from "@/generated/prisma/client";
import { addBusinessHours } from "./deadline";
import { wrapEssay } from "./essay-lines";
import { needsCorrectionPayment, UNPAID_CORRECTION_NOTE } from "./extra";

/** Folga para o envio chegar depois do fim do tempo em rede lenta. */
export const SUBMIT_GRACE_SECONDS = 30;

export const essayHash = (text: string) => createHash("sha256").update(text, "utf8").digest("hex");

export function simuladoEndsAt(session: { startedAt: Date; limitSeconds: number }): Date {
  return new Date(session.startedAt.getTime() + session.limitSeconds * 1000);
}

/**
 * Corrige a objetiva e encerra. Com redação escrita, o simulado fica "em correção" (nada é mostrado ao aluno); sem
 * redação na prova, ou com a folha em branco, o resultado já é liberado. Simulado extra com redação escrita e correção não
 * paga (o aluno escolheu entregar sem ela, ou o tempo acabou) também é liberado, com a redação sem correção.
 * Chamar duas vezes não faz mal.
 */
export async function closeSimulado(db: PrismaClient, sessionId: string, now: Date = new Date()): Promise<boolean> {
  const session = await db.quizSession.findFirst({
    where: { id: sessionId, kind: "SIMULADO" },
    include: {
      simulado: { include: { essay: true } },
      answers: { select: { id: true, chosenLabel: true, question: { select: { options: { where: { isCorrect: true }, select: { label: true } } } } } },
    },
  });
  if (!session?.simulado || session.finishedAt) return false;

  const ends = simuladoEndsAt(session);
  const finishedAt = now < ends ? now : ends;
  const hits = session.answers.filter((a) => a.chosenLabel !== null && a.question.options.some((o) => o.label === a.chosenLabel)).map((a) => a.id);
  const hitSet = new Set(hits);
  const essay = session.simulado.essay;
  const lines = essay ? wrapEssay(essay.text).length : 0;
  const unpaid = !!essay && needsCorrectionPayment(session.simulado, lines);
  const awaiting = !!essay && lines > 0 && !unpaid;

  return db.$transaction(async (tx) => {
    const claimed = await tx.quizSession.updateMany({
      where: { id: sessionId, finishedAt: null },
      data: { finishedAt, autoSubmitted: now >= ends, score: hits.length },
    });
    if (claimed.count === 0) return false;
    await tx.quizAnswer.updateMany({ where: { id: { in: hits } }, data: { isCorrect: true } });
    await tx.quizAnswer.updateMany({ where: { id: { in: session.answers.map((a) => a.id).filter((id) => !hitSet.has(id)) } }, data: { isCorrect: false } });
    if (essay) {
      await tx.simuladoEssay.update({
        where: { id: essay.id },
        data: {
          lineCount: lines,
          textHash: essayHash(essay.text),
          ...(awaiting
            ? {}
            : {
                score: 0,
                correctedAt: finishedAt,
                correction: { notaZero: unpaid ? UNPAID_CORRECTION_NOTE : "Redação não entregue: a folha definitiva ficou em branco." },
              }),
        },
      });
    }
    await tx.simulado.update({
      where: { id: sessionId },
      data: awaiting
        ? { status: "EM_CORRECAO", submittedAt: finishedAt, dueAt: addBusinessHours(finishedAt) }
        : { status: "CORRIGIDO", submittedAt: finishedAt, releasedAt: finishedAt },
    });
    await tx.timeLog.create({
      data: {
        userId: session.userId,
        seconds: Math.max(1, Math.round((finishedAt.getTime() - session.startedAt.getTime()) / 1000)),
        startedAt: session.startedAt,
        endedAt: finishedAt,
        source: "TIMER",
        note: "Simulado",
      },
    });
    return true;
  });
}

/** Encerra os simulados cujo tempo acabou sem entrega (aluno fechou a aba). */
export async function closeExpiredSimulados(db: PrismaClient, userId?: string, now: Date = new Date()): Promise<number> {
  const open = await db.quizSession.findMany({
    where: { kind: "SIMULADO", finishedAt: null, simulado: { is: {} }, ...(userId ? { userId } : {}) },
    select: { id: true, startedAt: true, limitSeconds: true },
  });
  let closed = 0;
  for (const s of open) {
    if (now.getTime() < simuladoEndsAt(s).getTime() + SUBMIT_GRACE_SECONDS * 1000) continue;
    if (await closeSimulado(db, s.id, now)) closed++;
  }
  return closed;
}
