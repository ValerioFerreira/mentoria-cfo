import type { Metadata } from "next";
import Link from "next/link";
import { notFound, redirect } from "next/navigation";
import { ArrowLeft, CircleCheck, CircleX, Flag, Hourglass } from "lucide-react";
import { OptionNote } from "@/components/option-note";
import { RichContent } from "@/components/rich-content";
import { MarkSimuladoSeen, PracticeTopicButton } from "@/components/simulado-result-actions";
import { Badge, Card, InfoTip, LinkButton, PageHeader, Progress, Ring, SectionTitle, cx } from "@/components/ui";
import { blendProfiles, profileSlug, profilesForContest } from "@/lib/approval";
import { requireUser } from "@/lib/auth/dal";
import { db } from "@/lib/db";
import { APP_TIMEZONE } from "@/lib/plan-time";
import type { Blueprint } from "@/lib/simulado/build";
import { closeExpiredSimulados } from "@/lib/simulado/close";
import type { EssayCorrection } from "@/lib/simulado/correction";
import { fmtDeadline } from "@/lib/simulado/deadline";
import { wrapEssay } from "@/lib/simulado/essay-lines";
import { simuladosEnabled } from "@/lib/simulado/flags";
import { blanks, byDifficulty, essayLosses, topicsToReinforce, type InsightRow } from "@/lib/simulado/insights";
import { examConfig, examSubject, scoreSimulado } from "@/lib/simulado/score";
import { canUserAccessCoreFeatures } from "@/lib/system-settings";
import { fmtDuration } from "@/lib/ui-format";

export const metadata: Metadata = { title: "Resultado do simulado" };

const fmtDay = new Intl.DateTimeFormat("pt-BR", { timeZone: APP_TIMEZONE, day: "2-digit", month: "2-digit", year: "numeric" });
const num = (n: number) => n.toLocaleString("pt-BR", { maximumFractionDigits: 2 });
const pct = (a: number, b: number) => (b ? Math.round((a / b) * 100) : 0);

export default async function SimuladoResultadoPage({ params }: { params: Promise<{ id: string }> }) {
  const user = await requireUser();
  if (!simuladosEnabled() || !(await canUserAccessCoreFeatures(user.role, user.id))) redirect("/simulados");
  const { id } = await params;
  await closeExpiredSimulados(db, user.id);

  const simulado = await db.simulado.findFirst({
    where: { id, userId: user.id },
    include: { session: true, essay: { include: { prompt: { select: { title: true } } } } },
  });
  if (!simulado) notFound();
  const { session, essay, contest } = simulado;
  if (!session.finishedAt) redirect(`/simulados/${id}`);

  const config = examConfig(contest);
  const usedSeconds = Math.max(1, Math.round((session.finishedAt.getTime() - session.startedAt.getTime()) / 1000));
  const header = (
    <div className="space-y-4">
      <Link href="/simulados" className="inline-flex items-center gap-1.5 text-sm font-semibold text-muted transition hover:text-text">
        <ArrowLeft className="h-4 w-4" aria-hidden />
        Simulados
      </Link>
      <PageHeader eyebrow={`Entregue em ${fmtDay.format(session.finishedAt)}`} title="Resultado" description={session.title} />
    </div>
  );

  if (!simulado.releasedAt) {
    // antes da liberação nada sobre acertos é lido nem mostrado
    const answered = await db.quizAnswer.count({ where: { sessionId: id, chosenLabel: { not: null } } });
    return (
      <div className="mx-auto max-w-3xl space-y-6">
        {header}
        <Card className="space-y-3 p-8 text-center">
          <Hourglass className="mx-auto h-10 w-10 text-gold-text" aria-hidden />
          <h2 className="font-display text-3xl font-bold uppercase">Em correção</h2>
          {simulado.dueAt && (
            <p className="text-sm">
              A prova e a redação serão corrigidas até <strong>{fmtDeadline(simulado.dueAt)}</strong>.
            </p>
          )}
          <p className="text-sm text-muted">Avisaremos por e-mail quando o resultado sair.</p>
          <p className="text-sm text-muted">
            {answered} de {session.total} questões marcadas · redação com {essay?.lineCount ?? 0} linhas · {fmtDuration(usedSeconds)} de prova
          </p>
        </Card>
      </div>
    );
  }

  const answers = await db.quizAnswer.findMany({
    where: { sessionId: id },
    orderBy: { position: "asc" },
    include: { question: { include: { options: { orderBy: { label: "asc" } } } } },
  });
  const score = scoreSimulado(
    contest,
    answers.map((a) => ({ subjectId: a.question.subjectId, correct: a.isCorrect === true })),
    essay?.score,
  );

  const blueprint = simulado.blueprint as unknown as Blueprint;
  const seatOf = new Map(blueprint.seats.map((s) => [s.questionId, s]));
  const rows: InsightRow[] = answers.map((a) => ({
    subjectId: a.question.subjectId,
    topicKey: seatOf.get(a.questionId)?.topicId ?? `${a.question.subjectId}:outros`,
    difficulty: seatOf.get(a.questionId)?.difficulty ?? 2,
    correct: a.isCorrect === true,
    blank: a.chosenLabel === null,
    flagged: a.flagged,
  }));
  const reinforce = topicsToReinforce(rows, blueprint.topics);
  const difficulty = byDifficulty(rows);
  const empty = blanks(rows);
  const profiles = profilesForContest(contest);
  const approved = profiles.length ? blendProfiles(profiles) : null;

  const previous = await db.simulado.findMany({
    where: { userId: user.id, contest, releasedAt: { not: null }, createdAt: { lt: simulado.createdAt } },
    orderBy: { createdAt: "desc" },
    take: 4,
    select: { id: true, createdAt: true, session: { select: { score: true, total: true } } },
  });

  const correction = (essay?.correction ?? null) as EssayCorrection | null;
  const criterionName = new Map(config.essay?.criteria.map((c) => [c.id, c.name]));

  return (
    <div className="mx-auto max-w-4xl space-y-8">
      <MarkSimuladoSeen id={id} />
      {header}

      <Card className="space-y-6">
        <div className="flex flex-wrap items-center gap-6">
          <Ring value={score.percent / 100} size={112} stroke={11} color={score.passed ? "var(--ok)" : "var(--primary)"} label={`${score.percent}% na objetiva`}>
            <span className="font-display text-3xl font-bold leading-none tabular">{score.percent}%</span>
          </Ring>
          <div className="min-w-0 space-y-1">
            <Badge tone={score.passed ? "ok" : "primary"}>{score.passed ? "Dentro dos cortes do edital" : "Abaixo de algum corte do edital"}</Badge>
            <p className="font-display text-3xl font-bold uppercase tabular">
              {score.correct} de {score.total} acertos
            </p>
            {score.essay && (
              <p className="text-sm">
                Redação: <strong>{num(score.essay.score ?? 0)}</strong> de {score.essay.max} · Nota total:{" "}
                <strong>{num(score.finalScore ?? 0)}</strong> de {score.finalMax}
              </p>
            )}
            <p className="text-xs text-muted">
              {fmtDuration(usedSeconds)} de {fmtDuration(session.limitSeconds)}
              {empty.blank > 0 && ` · ${empty.blank} em branco`}
              {empty.flaggedBlank > 0 && ` (${empty.flaggedBlank} marcadas para revisar)`}
            </p>
          </div>
        </div>

        <ul className="grid gap-2 border-t border-border pt-4 sm:grid-cols-2 lg:grid-cols-3">
          {score.blocks.map((b) => (
            <Cut key={b.block} name={b.name} ok={b.passed} value={`${b.correct}/${b.total}`} rule={b.min > 0 ? `mínimo ${b.min}` : "sem mínimo"} />
          ))}
          <Cut name="Total" ok={score.totalPassed} value={`${score.correct}/${score.total}`} rule={`mínimo ${score.minCorrect}`} />
          {score.noZeroRequired && (
            <Cut name="Não zerar" ok={score.zeroed.length === 0} value={score.zeroed.length ? `${score.zeroed.length} zerada(s)` : "Nenhuma"} rule={score.zeroed.join(", ") || "todas pontuadas"} />
          )}
          {score.essay && (
            <Cut name="Redação" ok={!!score.essay.passed} value={`${num(score.essay.score ?? 0)}/${score.essay.max}`} rule={`mínimo ${score.essay.min}`} />
          )}
        </ul>
      </Card>

      <section aria-labelledby="reforcar">
        <SectionTitle id="reforcar" info="Ordenados pelos seus erros e pelo peso de cada assunto na prova. O seu planejamento não muda.">
          Assuntos para reforçar
        </SectionTitle>
        {reinforce.length === 0 ? (
          <Card>
            <p className="text-sm">Você não errou nenhuma questão. Excelente prova.</p>
          </Card>
        ) : (
          <ul className="space-y-2">
            {reinforce.map((t) => (
              <li key={t.key} className="flex flex-wrap items-center gap-3 rounded-2xl border border-border bg-surface p-4 shadow-card">
                <div className="min-w-0 flex-1">
                  <p className="eyebrow">{examSubject(contest, t.subjectId)?.name ?? t.subjectId}</p>
                  <p className="text-sm font-semibold">{t.title}</p>
                </div>
                <p className="text-sm text-muted">
                  {t.wrong} de {t.total} errada(s)
                </p>
                <PracticeTopicButton subjectId={t.subjectId} topic={t.practiceTopic} />
              </li>
            ))}
          </ul>
        )}
      </section>

      <section aria-labelledby="materias">
        <SectionTitle id="materias">Por matéria</SectionTitle>
        <Card className="space-y-3">
          {score.subjects.map((s) => {
            const reference = approved?.subjects[profileSlug(s.subjectId)] ?? null;
            const value = s.total ? s.correct / s.total : 0;
            return (
              <div key={s.subjectId} className="space-y-1">
                <div className="flex flex-wrap items-baseline justify-between gap-2 text-sm">
                  <span className="font-semibold">{s.name}</span>
                  <span className="tabular text-muted">
                    <strong className="text-text">
                      {s.correct}/{s.total}
                    </strong>{" "}
                    ({pct(s.correct, s.total)}%){reference !== null && ` · aprovados: ${Math.round(reference * 100)}%`}
                  </span>
                </div>
                <Progress size="sm" value={value} color={value >= 0.7 ? "var(--ok)" : value >= 0.5 ? "var(--gold)" : "var(--primary)"} label={s.name} />
              </div>
            );
          })}
        </Card>
      </section>

      {(difficulty || previous.length > 0) && (
        <div className="grid gap-4 sm:grid-cols-2">
          {difficulty && (
            <Card className="space-y-2">
              <p className="eyebrow">Por dificuldade</p>
              {difficulty.levels.map((l) => (
                <p key={l.level} className="flex justify-between text-sm">
                  <span>{l.name}</span>
                  <span className="font-semibold tabular">
                    {l.correct}/{l.total} ({pct(l.correct, l.total)}%)
                  </span>
                </p>
              ))}
              {difficulty.message && <p className="text-xs text-muted">{difficulty.message}</p>}
            </Card>
          )}
          {previous.length > 0 && (
            <Card className="space-y-2">
              <p className="eyebrow">Evolução</p>
              {[...previous].reverse().map((p) => (
                <Link key={p.id} href={`/simulados/resultado/${p.id}`} className="flex justify-between text-sm hover:text-primary">
                  <span>{fmtDay.format(p.createdAt)}</span>
                  <span className="font-semibold tabular">{pct(p.session.score ?? 0, p.session.total)}%</span>
                </Link>
              ))}
              <p className="flex justify-between border-t border-border pt-2 text-sm font-bold">
                <span>Este</span>
                <span className="tabular">{score.percent}%</span>
              </p>
            </Card>
          )}
        </div>
      )}

      {essay && config.essay && (
        <EssayResult
          title={essay.prompt.title}
          text={essay.text}
          score={essay.score ?? 0}
          max={essay.maxScore}
          maxLines={config.essay.maxLines}
          correction={correction}
          criterionName={criterionName}
        />
      )}

      <section aria-labelledby="gabarito" className="space-y-3">
        <SectionTitle id="gabarito">Gabarito comentado</SectionTitle>
        {answers.map((a) => {
          const hit = a.isCorrect === true;
          return (
            <details key={a.id} className="rounded-2xl border border-border bg-surface shadow-card">
              <summary className="flex cursor-pointer flex-wrap items-center gap-2 p-4">
                <span className="font-display text-lg font-bold uppercase">Questão {a.position}</span>
                <span className="text-xs text-muted">{examSubject(contest, a.question.subjectId)?.name}</span>
                <span className="ml-auto flex items-center gap-2">
                  {a.flagged && <Flag className="h-3.5 w-3.5 text-gold-text" aria-label="marcada para revisar" />}
                  <Badge tone={hit ? "ok" : a.chosenLabel === null ? "neutral" : "primary"}>{hit ? "Acertou" : a.chosenLabel === null ? "Em branco" : "Errou"}</Badge>
                </span>
              </summary>
              <div className="space-y-3 border-t border-border p-4">
                {a.question.support && (
                  <div className="rounded-xl border border-border bg-surface-2 p-3 text-sm">
                    <RichContent content={a.question.support} />
                  </div>
                )}
                <div className="text-sm leading-relaxed">
                  <RichContent content={a.question.statement} />
                </div>
                <ul className="space-y-1.5">
                  {a.question.options.map((o) => {
                    const chosen = a.chosenLabel === o.label;
                    return (
                      <li
                        key={o.label}
                        className={cx(
                          "flex items-start gap-2.5 rounded-lg border p-2.5 text-sm",
                          o.isCorrect ? "border-ok/50 bg-ok/10" : chosen ? "border-primary/50 bg-primary/10" : "border-border",
                        )}
                      >
                        <span className="shrink-0 font-bold">{o.label})</span>
                        <div className="min-w-0 flex-1 break-words">
                          <RichContent content={o.text} />
                          {chosen && <span className="mt-0.5 block text-xs font-semibold text-muted">(sua resposta)</span>}
                          <OptionNote text={o.comment} className="mt-1" small />
                        </div>
                        {o.isCorrect && <CircleCheck className="h-4 w-4 shrink-0 text-ok" aria-label="correta" />}
                        {chosen && !o.isCorrect && <CircleX className="h-4 w-4 shrink-0 text-primary" aria-label="errada" />}
                      </li>
                    );
                  })}
                </ul>
                {a.question.explanation && (
                  <div className="rounded-xl bg-surface-3/70 p-3 text-sm">
                    <p className="eyebrow mb-1">Comentário</p>
                    <RichContent content={a.question.explanation} />
                  </div>
                )}
              </div>
            </details>
          );
        })}
      </section>

      <div className="flex justify-center pb-6">
        <LinkButton href="/simulados" variant="secondary">
          Voltar aos simulados
        </LinkButton>
      </div>
    </div>
  );
}

function Cut({ name, ok, value, rule }: { name: string; ok: boolean; value: string; rule: string }) {
  return (
    <li className={cx("rounded-xl border p-3", ok ? "border-ok/30 bg-ok/5" : "border-primary/30 bg-primary/5")}>
      <p className="flex justify-between text-xs font-bold">
        <span>{name}</span>
        <span className={ok ? "text-ok" : "text-primary"}>{ok ? "Atingido" : "Abaixo"}</span>
      </p>
      <p className="font-display text-2xl font-bold tabular">{value}</p>
      <p className="text-xs text-muted">{rule}</p>
    </li>
  );
}

function EssayResult({
  title,
  text,
  score,
  max,
  maxLines,
  correction,
  criterionName,
}: {
  title: string;
  text: string;
  score: number;
  max: number;
  maxLines: number;
  correction: EssayCorrection | null;
  criterionName: Map<string, string>;
}) {
  const lines = wrapEssay(text);
  const notes = correction?.anotacoes ?? [];
  const noted = new Set(notes.map((n) => n.linha));
  const losses = essayLosses(correction?.criterios ?? []);

  return (
    <section aria-labelledby="redacao" className="space-y-3">
      <SectionTitle id="redacao" aside={`${num(score)} de ${max} pontos`}>
        Redação
      </SectionTitle>
      <Card className="space-y-5">
        <p className="text-sm font-semibold">{title}</p>

        {correction?.notaZero && <p className="rounded-xl bg-danger-soft p-3 text-sm text-primary">Nota zero: {correction.notaZero}</p>}

        {correction?.parecer && <p className="whitespace-pre-line text-sm leading-relaxed">{correction.parecer}</p>}

        {!!correction?.criterios?.length && (
          <ul className="space-y-3">
            {correction.criterios.map((c) => (
              <li key={c.id} className="space-y-1">
                <p className="flex flex-wrap justify-between gap-2 text-sm font-semibold">
                  <span>{criterionName.get(c.id) ?? c.id}</span>
                  <span className="tabular">
                    {num(c.nota)}/{c.max}
                  </span>
                </p>
                <Progress size="sm" value={c.max ? c.nota / c.max : 0} label={criterionName.get(c.id) ?? c.id} />
                <p className="text-xs text-muted">{c.justificativa}</p>
              </li>
            ))}
          </ul>
        )}

        {!!correction?.erros?.length && (
          <div className="space-y-1">
            <p className="eyebrow flex items-center gap-1.5">
              Erros descontados ({correction.erros.length})
              <InfoTip align="start">Na prova do Cebraspe a nota é a de conteúdo menos 6 × número de erros ÷ linhas escritas.</InfoTip>
            </p>
            <ul className="space-y-0.5 text-sm">
              {correction.erros.map((e, i) => (
                <li key={i}>
                  <span className="font-mono text-xs text-muted">linha {e.linha}</span> “{e.trecho}” · {e.tipo}
                </li>
              ))}
            </ul>
          </div>
        )}

        <div className="grid gap-4 sm:grid-cols-2">
          {!!correction?.pontosFortes?.length && (
            <div>
              <p className="eyebrow mb-1">O que funcionou</p>
              <ul className="list-disc space-y-1 pl-5 text-sm">
                {correction.pontosFortes.map((p, i) => (
                  <li key={i}>{p}</li>
                ))}
              </ul>
            </div>
          )}
          {!!correction?.prioridades?.length && (
            <div>
              <p className="eyebrow mb-1">Prioridades para a próxima</p>
              <ol className="list-decimal space-y-1 pl-5 text-sm">
                {correction.prioridades.map((p, i) => (
                  <li key={i}>{p}</li>
                ))}
              </ol>
              {losses.length > 0 && (
                <p className="mt-2 text-xs text-muted">Onde mais perdeu: {criterionName.get(losses[0].id) ?? losses[0].id}.</p>
              )}
            </div>
          )}
        </div>

        {lines.length > 0 && (
          <div className="space-y-2">
            <p className="eyebrow">Seu texto</p>
            <ol className="overflow-x-auto rounded-xl border border-border bg-surface-2 p-3 font-mono text-[13px] leading-7">
              {lines.map((l, i) => (
                <li key={i} className={cx("flex gap-3", i >= maxLines && "text-muted line-through")}>
                  <span className="w-6 shrink-0 select-none text-right text-muted">{i + 1}</span>
                  <span className={cx("whitespace-pre", noted.has(i + 1) && "bg-gold-soft")}>{l}</span>
                </li>
              ))}
            </ol>
          </div>
        )}

        {notes.length > 0 && (
          <div className="space-y-2">
            <p className="eyebrow">Anotações do corretor</p>
            <ul className="space-y-2">
              {notes.map((n, i) => (
                <li key={i} className="rounded-xl border border-border p-3 text-sm">
                  <p className="text-xs font-semibold text-muted">
                    Linha {n.linha} · {n.tipo}
                  </p>
                  <p className="font-mono text-[13px]">“{n.trecho}”</p>
                  <p className="mt-1">{n.comentario}</p>
                  {n.sugestao && <p className="mt-1 text-ok">Sugestão: {n.sugestao}</p>}
                </li>
              ))}
            </ul>
          </div>
        )}

        {correction?.reescritaExemplo && (
          <details>
            <summary className="cursor-pointer text-sm font-semibold">Exemplo de reescrita</summary>
            <p className="mt-2 whitespace-pre-line text-sm leading-relaxed">{correction.reescritaExemplo}</p>
          </details>
        )}
      </Card>
    </section>
  );
}
