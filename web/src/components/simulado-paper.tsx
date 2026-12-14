"use client";

import { useRouter } from "next/navigation";
import { useCallback, useEffect, useRef, useState, type ReactNode } from "react";
import { createPortal } from "react-dom";
import { Clock, Flag, Grid3x3, Send, X } from "lucide-react";
import { RichContent, formatInlineRich } from "@/components/rich-content";
import { CorrectionPay } from "@/components/simulado-correction-pay";
import { SimuladoEssaySheet, type PaperEssay } from "@/components/simulado-essay";
import { Alert, Button, Card, InfoTip, cx } from "@/components/ui";
import { useEliminations } from "@/components/use-eliminations";
import { resolveClick } from "@/lib/quiz/eliminations";
import { finishSimulado, saveSimuladoAnswer, saveSimuladoEssay } from "@/lib/simulado/actions";
import { wrapEssay } from "@/lib/simulado/essay-lines";
import { fmtClock, fmtDuration } from "@/lib/ui-format";

export type { PaperEssay };

export interface PaperQuestion {
  position: number;
  subjectName: string;
  blockName: string;
  statement: string;
  support: string | null;
  options: { label: string; text: string }[];
  chosenLabel: string | null;
  flagged: boolean;
}

interface Mark {
  chosenLabel: string | null;
  flagged: boolean;
}

/** tempo para o 2º clique de um duplo cancelar o salvamento do 1º */
const SAVE_DELAY_MS = 250;
const ESSAY_DELAY_MS = 4000;
const RETRY_MS = 5000;

/** Cópia local do que ainda não chegou ao servidor (queda de conexão, aba fechada). */
const backupKey = (sessionId: string) => `sim:${sessionId}`;
interface Backup {
  marks: [number, Mark][];
  essay: { text: string; draft: string } | null;
}

export function SimuladoPaper({
  sessionId,
  title,
  limitSeconds,
  remainingSeconds,
  questions,
  essay,
  extraCorrection = null,
}: {
  sessionId: string;
  title: string;
  limitSeconds: number;
  remainingSeconds: number;
  questions: PaperQuestion[];
  essay: PaperEssay | null;
  /** simulado extra com redação: a correção é paga à parte (`testPay` = botão de teste do usuário local) */
  extraCorrection?: { paid: boolean; testPay: boolean } | null;
}) {
  const router = useRouter();
  const [paid, setPaid] = useState(extraCorrection?.paid ?? true);
  const [marks, setMarks] = useState<Record<number, Mark>>(() =>
    Object.fromEntries(questions.map((q) => [q.position, { chosenLabel: q.chosenLabel, flagged: q.flagged }])),
  );
  const [text, setText] = useState({ text: essay?.text ?? "", draft: essay?.draft ?? "" });
  const [left, setLeft] = useState(remainingSeconds);
  const [status, setStatus] = useState<"salvo" | "salvando" | "sem-conexao">("salvo");
  const [confirming, setConfirming] = useState(false);
  const [sheetOpen, setSheetOpen] = useState(false);
  const [submitting, setSubmitting] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const dirty = useRef(new Map<number, Mark>());
  const dirtyEssay = useRef<{ text: string; draft: string } | null>(null);
  const answerTimer = useRef<ReturnType<typeof setTimeout> | null>(null);
  const essayTimer = useRef<ReturnType<typeof setTimeout> | null>(null);
  const flushing = useRef<Promise<boolean> | null>(null);
  const finishing = useRef(false);

  const persist = useCallback(() => {
    try {
      const backup: Backup = { marks: [...dirty.current], essay: dirtyEssay.current };
      if (backup.marks.length || backup.essay) localStorage.setItem(backupKey(sessionId), JSON.stringify(backup));
      else localStorage.removeItem(backupKey(sessionId));
    } catch {
      /* sem storage: o reenvio continua em memória */
    }
  }, [sessionId]);

  /** Envia o que está pendente. true = tudo chegou. Chamadas simultâneas esperam a mesma. */
  const flush = useCallback((): Promise<boolean> => {
    if (flushing.current) return flushing.current;
    const run = async () => {
      if (!dirty.current.size && !dirtyEssay.current) return true;
      setStatus("salvando");
      try {
        while (dirty.current.size || dirtyEssay.current) {
          const next = dirty.current.entries().next().value;
          if (next) {
            const [position, mark] = next;
            const res = await saveSimuladoAnswer({ sessionId, position, ...mark });
            if (!res.ok) {
              router.refresh(); // prova entregue ou tempo esgotado: o servidor manda para o resultado
              return false;
            }
            if (dirty.current.get(position) === mark) dirty.current.delete(position);
          } else {
            const sent = dirtyEssay.current!;
            const res = await saveSimuladoEssay({ sessionId, ...sent });
            if (!res.ok) {
              router.refresh();
              return false;
            }
            if (dirtyEssay.current === sent) dirtyEssay.current = null;
          }
          persist();
        }
        setStatus("salvo");
        return true;
      } catch {
        setStatus("sem-conexao");
        return false;
      }
    };
    flushing.current = run().finally(() => {
      flushing.current = null;
    });
    return flushing.current;
  }, [sessionId, router, persist]);

  const setMark = useCallback(
    (position: number, next: Mark) => {
      setMarks((m) => ({ ...m, [position]: next }));
      dirty.current.set(position, next);
      persist();
      if (answerTimer.current) clearTimeout(answerTimer.current);
      answerTimer.current = setTimeout(() => void flush(), SAVE_DELAY_MS);
    },
    [flush, persist],
  );

  const setEssayText = useCallback(
    (next: { text: string; draft: string }) => {
      setText(next);
      dirtyEssay.current = next;
      persist();
      if (essayTimer.current) clearTimeout(essayTimer.current);
      essayTimer.current = setTimeout(() => void flush(), ESSAY_DELAY_MS);
    },
    [flush, persist],
  );

  // recupera o que ficou sem enviar numa visita anterior
  useEffect(() => {
    const restore = () => {
      try {
        const raw = localStorage.getItem(backupKey(sessionId));
        if (!raw) return;
        const backup = JSON.parse(raw) as Backup;
        for (const [position, mark] of backup.marks ?? []) {
          dirty.current.set(position, mark);
          setMarks((m) => ({ ...m, [position]: mark }));
        }
        if (backup.essay) {
          dirtyEssay.current = backup.essay;
          setText(backup.essay);
        }
        void flush();
      } catch {
        /* cópia ilegível: vale o servidor */
      }
    };
    const t = setTimeout(restore, 0);
    return () => clearTimeout(t);
  }, [sessionId, flush]);

  // reenvio quando a conexão volta, e aviso ao sair com algo pendente
  useEffect(() => {
    const retry = setInterval(() => {
      if (!essayTimer.current || status === "sem-conexao") void flush();
    }, RETRY_MS);
    const online = () => void flush();
    const leaving = (e: BeforeUnloadEvent) => {
      if (dirty.current.size || dirtyEssay.current) {
        void flush();
        e.preventDefault();
      }
    };
    window.addEventListener("online", online);
    window.addEventListener("beforeunload", leaving);
    return () => {
      clearInterval(retry);
      window.removeEventListener("online", online);
      window.removeEventListener("beforeunload", leaving);
    };
  }, [flush, status]);

  /** `withoutEssay`: entrega mesmo sem a correção extra paga (escolha do aluno ou tempo esgotado). */
  const finish = useCallback(async (opts: { withoutEssay?: boolean } = {}) => {
    if (finishing.current) return;
    finishing.current = true;
    setSubmitting(true);
    setError(null);
    if (answerTimer.current) clearTimeout(answerTimer.current);
    if (essayTimer.current) clearTimeout(essayTimer.current);
    try {
      await flushing.current;
      if (!(await flush())) throw new Error("pendente");
      const res = await finishSimulado(sessionId, opts);
      if (!res.ok && "paymentRequired" in res) {
        // a correção ainda não foi paga: a janela continua aberta com o Pix
        finishing.current = false;
        setSubmitting(false);
        setPaid(false);
        return;
      }
      if (!res.ok) throw new Error(res.error);
      localStorage.removeItem(backupKey(sessionId));
      router.replace(`/simulados/resultado/${sessionId}`);
    } catch {
      finishing.current = false;
      setSubmitting(false);
      setConfirming(false);
      setError("Não foi possível entregar agora. Confira a conexão e tente de novo.");
    }
  }, [flush, router, sessionId]);

  // cronômetro pelo tempo que o servidor informou (não depende do relógio do computador estar certo)
  useEffect(() => {
    const end = Date.now() + remainingSeconds * 1000;
    const tick = () => setLeft(Math.max(0, Math.ceil((end - Date.now()) / 1000)));
    const interval = setInterval(tick, 1000);
    return () => clearInterval(interval);
  }, [remainingSeconds]);

  useEffect(() => {
    if (left > 0) return;
    const now = setTimeout(() => void finish({ withoutEssay: true }), 0);
    const retry = setInterval(() => void finish({ withoutEssay: true }), RETRY_MS);
    return () => {
      clearTimeout(now);
      clearInterval(retry);
    };
  }, [left, finish]);

  // dois cliques riscam a alternativa
  const elim = useEliminations(sessionId);
  const snap = useRef<{ key: string; out: boolean; chosen: string | null } | null>(null);
  const clickOption = (position: number, label: string, detail: number) => {
    const mark = marks[position];
    const key = `${position}:${label}`;
    if (detail <= 1) snap.current = { key, out: elim.isOut(position, label), chosen: mark.chosenLabel };
    const before = snap.current?.key === key ? snap.current : { key, out: elim.isOut(position, label), chosen: mark.chosenLabel };
    const r = resolveClick(label, detail, before);
    if (!r) return;
    elim.set(position, label, r.out);
    setMark(position, { ...mark, chosenLabel: r.chosen });
  };

  /** marcação direto na folha de respostas */
  const fill = (position: number, label: string) => {
    const mark = marks[position];
    elim.set(position, label, false);
    setMark(position, { ...mark, chosenLabel: mark.chosenLabel === label ? null : label });
  };

  const total = questions.length;
  const answered = Object.values(marks).filter((m) => m.chosenLabel).length;
  const flagged = Object.values(marks).filter((m) => m.flagged).length;
  const essayLines = essay ? wrapEssay(text.text).length : 0;
  const mustPay = !!extraCorrection && !paid && essayLines > 0;

  // textos de apoio repetidos em questões seguidas aparecem uma vez só
  const supportEnd = new Map<number, number>();
  const hiddenSupport = new Set<number>();
  for (let i = 0; i < total; ) {
    let j = i + 1;
    while (questions[i].support && j < total && questions[j].support === questions[i].support) hiddenSupport.add(questions[j++].position);
    if (questions[i].support) supportEnd.set(questions[i].position, questions[j - 1].position);
    i = j;
  }

  const answerSheet = (
    <AnswerSheet
      questions={questions}
      marks={marks}
      onFill={fill}
      onJump={() => setSheetOpen(false)}
      hasEssay={!!essay}
      essayLines={essayLines}
      maxLines={essay?.maxLines ?? 0}
    />
  );

  return (
    <div className="space-y-4">
      <div className="sticky top-[3.6rem] z-20 flex flex-wrap items-center justify-between gap-3 rounded-2xl border border-white/10 bg-ink p-3 text-on-ink shadow-lg lg:top-2">
        <div className="min-w-0">
          <h1 className="truncate font-display text-sm font-bold uppercase tracking-wide">{title}</h1>
          <p className="text-xs text-on-ink-muted" aria-live="polite">
            {answered} de {total} marcadas · {flagged} para revisar ·{" "}
            {status === "salvando" ? "salvando..." : status === "sem-conexao" ? "sem conexão: guardado neste aparelho" : "salvo"}
          </p>
        </div>
        <div className="ml-auto flex items-center gap-2">
          <p
            className={cx("flex items-center gap-1.5 rounded-xl px-3 py-1.5 font-mono text-sm font-bold tabular", left < 900 ? "bg-primary text-on-primary" : "bg-white/10")}
            aria-label={`Tempo restante: ${fmtDuration(left)}`}
          >
            <Clock className="h-4 w-4" aria-hidden />
            {fmtClock(left * 1000)}
          </p>
          <Button size="sm" onClick={() => setConfirming(true)} disabled={submitting}>
            <Send className="h-3.5 w-3.5" aria-hidden />
            Entregar
          </Button>
        </div>
      </div>

      {error && <Alert tone="danger">{error}</Alert>}

      <div className="flex items-start justify-center gap-5">
        <div className="min-w-0 max-w-[46rem] flex-1 space-y-4">
          <section className="paper-sheet space-y-3">
            <p className="eyebrow">Caderno de prova</p>
            <h2 className="font-display text-3xl font-bold uppercase leading-tight">{title}</h2>
            <ul className="paper-text list-disc space-y-1 pl-5 text-[15px]">
              <li>
                {total} questões de múltipla escolha{essay ? " e uma redação" : ""}, em {fmtDuration(limitSeconds)}. O cronômetro não pausa.
              </li>
              <li>Marque na própria questão ou na folha de respostas. Suas marcações são salvas sozinhas.</li>
              <li>Dois cliques numa alternativa a riscam; um clique devolve.</li>
              <li>Ao fim do tempo, a prova é entregue como estiver.</li>
            </ul>
          </section>

          <section className="paper-sheet paper-text">
            {questions.map((q, i) => {
              const previous = questions[i - 1];
              const newSubject = !previous || previous.subjectName !== q.subjectName;
              const end = supportEnd.get(q.position);
              const mark = marks[q.position];
              return (
                <div key={q.position}>
                  {newSubject && (
                    <header className={cx("mb-5 border-b-2 border-text pb-1 font-sans", i > 0 && "mt-10")}>
                      {q.blockName && <p className="eyebrow">{q.blockName}</p>}
                      <h3 className="font-display text-xl font-bold uppercase">{q.subjectName}</h3>
                    </header>
                  )}
                  {q.support && !hiddenSupport.has(q.position) && (
                    <div className="mb-4 border-l-2 border-border-strong pl-4 text-[14px] leading-relaxed">
                      {end !== q.position && (
                        <p className="mb-1 font-sans text-xs font-bold uppercase tracking-wider text-muted">
                          Texto para as questões {q.position} a {end}
                        </p>
                      )}
                      <RichContent content={q.support} />
                    </div>
                  )}
                  <article id={`q${q.position}`} className="mb-8 scroll-mt-32" aria-label={`Questão ${q.position}`}>
                    <div className="mb-2 flex items-center justify-between gap-3 font-sans">
                      <p className="font-display text-lg font-bold uppercase">Questão {q.position}</p>
                      <button
                        type="button"
                        aria-pressed={mark.flagged}
                        onClick={() => setMark(q.position, { ...mark, flagged: !mark.flagged })}
                        className={cx(
                          "flex cursor-pointer items-center gap-1 rounded-lg px-2 py-1 text-xs font-semibold transition",
                          mark.flagged ? "bg-gold text-ink" : "text-muted hover:bg-surface-3",
                        )}
                      >
                        <Flag className="h-3.5 w-3.5" aria-hidden />
                        {mark.flagged ? "Para revisar" : "Revisar"}
                      </button>
                    </div>
                    <div className="text-[15px] leading-relaxed">
                      <RichContent content={q.statement} />
                    </div>
                    <div className="mt-3 space-y-1">
                      {q.options.map((o) => {
                        const selected = mark.chosenLabel === o.label;
                        const out = elim.isOut(q.position, o.label);
                        return (
                          <button
                            key={o.label}
                            type="button"
                            aria-pressed={selected}
                            onClick={(e) => clickOption(q.position, o.label, e.detail)}
                            className={cx(
                              "flex w-full cursor-pointer touch-manipulation select-none items-start gap-3 rounded-lg px-2 py-1.5 text-left text-[15px] transition hover:bg-surface-2",
                              selected && "bg-primary-soft",
                              out && "opacity-45",
                            )}
                          >
                            <span
                              className={cx(
                                "relative mt-0.5 flex h-6 w-6 shrink-0 items-center justify-center rounded-full border-2 font-sans text-xs font-bold",
                                selected ? "border-text bg-text text-surface" : "border-border-strong",
                              )}
                            >
                              {o.label}
                              {out && <span aria-hidden className="pointer-events-none absolute inset-x-0 top-1/2 h-0.5 -rotate-45 rounded bg-current" />}
                            </span>
                            <span className={cx("min-w-0 flex-1 leading-snug", out && "line-through decoration-2")}>{formatInlineRich(o.text)}</span>
                          </button>
                        );
                      })}
                    </div>
                  </article>
                </div>
              );
            })}
          </section>

          {essay && <SimuladoEssaySheet essay={essay} text={text.text} draft={text.draft} onChange={setEssayText} />}

          <div className="flex justify-center pb-24 pt-2 xl:pb-6">
            <Button size="lg" onClick={() => setConfirming(true)} disabled={submitting}>
              <Send className="h-4 w-4" aria-hidden />
              Entregar a prova
            </Button>
          </div>
        </div>

        <aside className="sticky top-24 hidden max-h-[calc(100vh-7rem)] w-60 shrink-0 overflow-y-auto rounded-2xl border border-border bg-surface p-3 shadow-card xl:block">
          {answerSheet}
        </aside>
      </div>

      <button
        type="button"
        onClick={() => setSheetOpen(true)}
        className="fixed bottom-20 right-4 z-30 flex cursor-pointer items-center gap-2 rounded-full bg-ink px-4 py-3 text-sm font-semibold text-on-ink shadow-lg lg:bottom-6 xl:hidden"
      >
        <Grid3x3 className="h-4 w-4" aria-hidden />
        Folha de respostas
      </button>

      {sheetOpen && (
        <Portal>
        <div className="fixed inset-0 z-50 flex items-end justify-center bg-black/60 xl:hidden" role="dialog" aria-modal="true" aria-label="Folha de respostas" onClick={() => setSheetOpen(false)}>
          <div className="max-h-[75vh] w-full max-w-md overflow-y-auto rounded-t-2xl bg-surface p-4" onClick={(e) => e.stopPropagation()}>
            <div className="mb-2 flex justify-end">
              <button type="button" onClick={() => setSheetOpen(false)} className="cursor-pointer rounded-lg p-1 text-muted hover:bg-surface-3" aria-label="Fechar">
                <X className="h-5 w-5" aria-hidden />
              </button>
            </div>
            {answerSheet}
          </div>
        </div>
        </Portal>
      )}

      {confirming && (
        <Portal>
        <div className="fixed inset-0 z-[100] flex items-center justify-center bg-black/60 p-4" role="dialog" aria-modal="true" aria-labelledby="entregar-titulo">
          <Card className="w-full max-w-md space-y-4">
            <h2 id="entregar-titulo" className="font-display text-2xl font-bold uppercase">
              Entregar a prova?
            </h2>
            <ul className="list-disc space-y-1 pl-5 text-sm">
              <li>
                {answered} de {total} questões marcadas{total > answered && ` (${total - answered} em branco)`}.
              </li>
              {flagged > 0 && <li>{flagged} marcadas para revisar.</li>}
              {essay && <li>{essayLines === 0 ? "A redação está em branco e vale zero." : `Redação com ${essayLines} ${essayLines === 1 ? "linha" : "linhas"}.`}</li>}
              <li>Depois de entregar não dá para voltar.</li>
            </ul>
            {mustPay && <CorrectionPay simuladoId={sessionId} testPay={!!extraCorrection?.testPay} onPaid={() => setPaid(true)} />}
            {extraCorrection && essayLines > 0 && paid && <Alert tone="info">Correção da redação paga. Pode entregar.</Alert>}
            <div className="flex flex-wrap justify-end gap-2">
              <Button variant="secondary" onClick={() => setConfirming(false)} disabled={submitting}>
                Voltar à prova
              </Button>
              {mustPay ? (
                <Button variant="ghost" onClick={() => void finish({ withoutEssay: true })} disabled={submitting}>
                  {submitting ? "Entregando..." : "Entregar sem corrigir a redação"}
                </Button>
              ) : (
                <Button onClick={() => void finish()} disabled={submitting}>
                  {submitting ? "Entregando..." : "Entregar"}
                </Button>
              )}
            </div>
          </Card>
        </div>
        </Portal>
      )}
    </div>
  );
}

/**
 * Os pop-ups vão direto para o <body>: um ancestral com animação (transform) faria o `fixed` se prender a ele, e a janela
 * "Entregar a prova?" aparecia no meio da prova, fora da tela de quem estava na redação.
 */
function Portal({ children }: { children: ReactNode }) {
  return typeof document === "undefined" ? null : createPortal(children, document.body);
}

function AnswerSheet({
  questions,
  marks,
  onFill,
  onJump,
  hasEssay,
  essayLines,
  maxLines,
}: {
  questions: PaperQuestion[];
  marks: Record<number, Mark>;
  onFill: (position: number, label: string) => void;
  onJump: () => void;
  hasEssay: boolean;
  essayLines: number;
  maxLines: number;
}) {
  return (
    <div className="space-y-2">
      <p className="eyebrow flex items-center gap-1.5">
        Folha de respostas
        <InfoTip align="start">Toque no número para ir à questão. O ponto dourado indica as marcadas para revisar.</InfoTip>
      </p>
      <ol className="space-y-0.5">
        {questions.map((q) => {
          const mark = marks[q.position];
          return (
            <li key={q.position} className="flex items-center justify-between gap-1">
              <a href={`#q${q.position}`} onClick={onJump} className="flex w-9 items-center gap-1 font-mono text-xs font-bold tabular hover:text-primary">
                {String(q.position).padStart(2, "0")}
                {mark.flagged && <span className="h-1.5 w-1.5 rounded-full bg-gold" aria-label="para revisar" />}
              </a>
              {q.options.map((o) => (
                <button
                  key={o.label}
                  type="button"
                  aria-pressed={mark.chosenLabel === o.label}
                  aria-label={`Questão ${q.position}, alternativa ${o.label}`}
                  onClick={() => onFill(q.position, o.label)}
                  className={cx(
                    "flex h-7 w-7 cursor-pointer items-center justify-center rounded-full border text-[11px] font-bold transition",
                    mark.chosenLabel === o.label ? "border-text bg-text text-surface" : "border-border-strong text-muted hover:border-text",
                  )}
                >
                  {o.label}
                </button>
              ))}
            </li>
          );
        })}
      </ol>
      {hasEssay && (
        <a href="#redacao" onClick={onJump} className="block rounded-lg border border-border px-3 py-2 text-xs font-semibold hover:border-primary">
          Redação: {essayLines} de {maxLines} linhas
        </a>
      )}
    </div>
  );
}
