"use client";

import { Alert, InfoTip, cx } from "@/components/ui";
import { ESSAY_CHARS_PER_LINE, wrapEssay } from "@/lib/simulado/essay-lines";

export interface PaperEssay {
  title: string;
  texts: { texto: string; fonte?: string }[];
  command: string;
  minLines: number;
  maxLines: number;
  maxScore: number;
  text: string;
  draft: string;
}

/** Número de cada linha visível do editor: linha em branco não gasta linha da folha (null). */
function gutter(text: string): (number | null)[] {
  const rows: (number | null)[] = [];
  let n = 0;
  for (const paragraph of text.split("\n")) {
    const wrapped = wrapEssay(paragraph);
    if (!wrapped.length) rows.push(null);
    else for (let i = 0; i < wrapped.length; i++) rows.push(++n);
  }
  return rows;
}

const noAssist = { spellCheck: false, autoCorrect: "off", autoCapitalize: "off", autoComplete: "off" } as const;

/** Folha de redação: tema, textos de apoio, rascunho (não corrigido) e a versão definitiva com linhas numeradas. */
export function SimuladoEssaySheet({
  essay,
  text,
  draft,
  onChange,
}: {
  essay: PaperEssay;
  text: string;
  draft: string;
  onChange: (next: { text: string; draft: string }) => void;
}) {
  const lines = wrapEssay(text);
  const used = lines.length;
  const rows = gutter(text);
  const visible = Math.max(essay.maxLines, rows.length) + 1;

  return (
    <section id="redacao" className="paper-sheet scroll-mt-32 space-y-6" aria-labelledby="redacao-titulo">
      <header className="border-b-2 border-text pb-2">
        <p className="eyebrow">Redação · até {essay.maxScore} pontos</p>
        <h2 id="redacao-titulo" className="font-display text-2xl font-bold uppercase">
          {essay.title}
        </h2>
      </header>

      <div className="paper-text space-y-4 text-[15px] leading-relaxed">
        {essay.texts.map((t, i) => (
          <figure key={i} className="space-y-1">
            <figcaption className="font-sans text-xs font-bold uppercase tracking-wider text-muted">Texto {i + 1}</figcaption>
            <blockquote className="whitespace-pre-line text-justify">{t.texto}</blockquote>
            {t.fonte && <p className="text-right font-sans text-xs text-muted">{t.fonte}</p>}
          </figure>
        ))}
        <p className="whitespace-pre-line rounded-md border border-border-strong p-4 font-sans text-sm font-semibold">{essay.command}</p>
      </div>

      <details className="rounded-xl border border-border bg-surface-2 p-4">
        <summary className="cursor-pointer text-sm font-semibold">Rascunho (opcional, não é corrigido)</summary>
        <textarea
          {...noAssist}
          aria-label="Rascunho da redação"
          value={draft}
          onChange={(e) => onChange({ text, draft: e.target.value })}
          rows={12}
          maxLength={8000}
          className="mt-3 w-full resize-y rounded-lg border border-border bg-surface p-3 font-mono text-[13px] leading-6 outline-none focus:border-primary"
        />
      </details>

      <div className="space-y-2">
        <div className="flex flex-wrap items-center justify-between gap-2">
          <h3 className="flex items-center gap-2 font-display text-lg font-bold uppercase">
            Versão definitiva
            <InfoTip align="start" label="Como as linhas são contadas">
              Só esta versão é corrigida. Cada linha tem {ESSAY_CHARS_PER_LINE} caracteres, como numa folha manuscrita, e cada parágrafo começa
              em linha nova. Colar texto é desativado.
            </InfoTip>
          </h3>
          <p
            className={cx("text-sm font-bold tabular", used > essay.maxLines ? "text-primary" : used >= essay.minLines ? "text-ok" : "text-muted")}
            aria-live="polite"
          >
            {used} de {essay.maxLines} linhas
          </p>
        </div>

        <div className="flex justify-center overflow-hidden rounded-lg border border-border-strong bg-surface px-3 py-2">
          <ol aria-hidden className="hidden w-8 shrink-0 select-none pr-2 text-right font-mono text-[13px] leading-8 text-muted md:block">
            {Array.from({ length: visible }, (_, i) => {
              const n = i < rows.length ? rows[i] : i - rows.length + used + 1;
              return (
                <li key={i} className={cx("h-8", n !== null && n > essay.maxLines && "text-primary")}>
                  {n ?? ""}
                </li>
              );
            })}
          </ol>
          <textarea
            {...noAssist}
            aria-label="Versão definitiva da redação"
            value={text}
            onChange={(e) => onChange({ text: e.target.value, draft })}
            onPaste={(e) => e.preventDefault()}
            onDrop={(e) => e.preventDefault()}
            rows={visible}
            maxLength={8000}
            className="essay-lines w-full resize-none overflow-hidden border-0 p-0 font-mono text-[13px] leading-8 outline-none md:w-[calc(70ch+1px)]"
          />
        </div>

        {used > essay.maxLines && <Alert tone="danger">Só as primeiras {essay.maxLines} linhas serão corrigidas.</Alert>}
        {used > 0 && used < essay.minLines && <Alert>O mínimo é de {essay.minLines} linhas.</Alert>}

        {used > 0 && (
          <details className="md:hidden">
            <summary className="cursor-pointer text-sm font-semibold">Ver como fica na folha</summary>
            <ol className="mt-2 list-decimal space-y-0.5 overflow-x-auto pl-8 font-mono text-xs leading-6">
              {lines.map((l, i) => (
                <li key={i} className={cx("whitespace-pre", i >= essay.maxLines && "text-primary")}>
                  {l}
                </li>
              ))}
            </ol>
          </details>
        )}
      </div>
    </section>
  );
}
