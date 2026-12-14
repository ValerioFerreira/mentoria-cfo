import type { Metadata } from "next";
import { notFound, redirect } from "next/navigation";
import { SimuladoPaper, type PaperEssay, type PaperQuestion } from "@/components/simulado-paper";
import { requireUser } from "@/lib/auth/dal";
import { db } from "@/lib/db";
import { closeExpiredSimulados, simuladoEndsAt } from "@/lib/simulado/close";
import { simuladosEnabled } from "@/lib/simulado/flags";
import { examConfig, examSubject } from "@/lib/simulado/score";
import { canUserAccessCoreFeatures } from "@/lib/system-settings";
import { isTestUser } from "@/lib/test-user";

export const metadata: Metadata = { title: "Simulado em andamento" };

const secondsUntil = (date: Date) => Math.max(0, Math.floor((date.getTime() - Date.now()) / 1000));

export default async function SimuladoSessionPage({ params }: { params: Promise<{ id: string }> }) {
  const user = await requireUser();
  if (!simuladosEnabled() || !(await canUserAccessCoreFeatures(user.role, user.id))) redirect("/simulados");

  const { id } = await params;
  await closeExpiredSimulados(db, user.id);

  const session = await db.quizSession.findFirst({
    where: { id, userId: user.id, kind: "SIMULADO" },
    include: {
      simulado: { include: { essay: { include: { prompt: true } } } },
      answers: {
        orderBy: { position: "asc" },
        select: {
          position: true,
          chosenLabel: true,
          flagged: true,
          // só o que a folha mostra: nunca o gabarito nem o comentário
          question: {
            select: {
              statement: true,
              support: true,
              subjectId: true,
              options: { orderBy: { label: "asc" }, select: { label: true, text: true } },
            },
          },
        },
      },
    },
  });
  if (!session?.simulado) notFound();
  if (session.finishedAt) redirect(`/simulados/resultado/${session.id}`);

  const { contest, essay } = session.simulado;
  const config = examConfig(contest);

  const questions: PaperQuestion[] = session.answers.map((a) => {
    const meta = examSubject(contest, a.question.subjectId);
    return {
      position: a.position,
      subjectName: meta?.name ?? a.question.subjectId,
      blockName: (meta && config.blocks[meta.block]?.name) ?? "",
      statement: a.question.statement,
      support: a.question.support,
      options: a.question.options,
      chosenLabel: a.chosenLabel,
      flagged: a.flagged,
    };
  });

  const paperEssay: PaperEssay | null =
    essay && config.essay
      ? {
          title: essay.prompt.title,
          texts: essay.prompt.motivatingTexts as unknown as { texto: string; fonte?: string }[],
          command: essay.prompt.command,
          minLines: config.essay.minLines,
          maxLines: config.essay.maxLines,
          maxScore: config.essay.maxScore,
          text: essay.text,
          draft: essay.draft,
        }
      : null;

  return (
    <SimuladoPaper
      sessionId={session.id}
      title={session.title ?? "Simulado"}
      limitSeconds={session.limitSeconds}
      remainingSeconds={secondsUntil(simuladoEndsAt(session))}
      questions={questions}
      essay={paperEssay}
      extraCorrection={
        session.simulado.extra && paperEssay ? { paid: !!session.simulado.correctionPaidAt, testPay: isTestUser(user.email) } : null
      }
    />
  );
}
