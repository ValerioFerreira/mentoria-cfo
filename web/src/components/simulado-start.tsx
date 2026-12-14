"use client";

import { useState, useSyncExternalStore, useTransition } from "react";
import { createPortal } from "react-dom";
import { Alert, Button, Card, InfoTip, cx, inputCls } from "@/components/ui";
import { startSimulado } from "@/lib/simulado/actions";
import { LEVEL_MIX, LEVEL_NAMES, LEVELS, type Level } from "@/lib/simulado/blueprint";
import { CORRECTION_BUSINESS_HOURS } from "@/lib/simulado/deadline";
import { extraCorrectionPrice } from "@/lib/simulado/extra";
import type { ForeignLang } from "@/lib/simulado/score";
import { fmtDuration } from "@/lib/ui-format";

export interface StartContest {
  contest: string;
  title: string;
  questions: number;
  durationMinutes: number;
  essay: { minLines: number; maxLines: number } | null;
  foreign: boolean;
}

const noop = () => () => {};

/**
 * Escolha do concurso, do nível e da língua, com confirmação antes de o cronômetro começar. Com `extra`, o simulado da semana
 * já foi feito: este é um simulado extra, com a correção da redação paga à parte.
 */
export function SimuladoStart({ contests, defaultForeignLang, extra = false }: { contests: StartContest[]; defaultForeignLang: ForeignLang; extra?: boolean }) {
  const isClient = useSyncExternalStore(noop, () => true, () => false);
  const [contest, setContest] = useState(contests[0]?.contest ?? "");
  const [level, setLevel] = useState<Level>("MEDIO");
  const [foreignLang, setForeignLang] = useState<ForeignLang>(defaultForeignLang);
  const [confirming, setConfirming] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [pending, startTransition] = useTransition();
  const chosen = contests.find((c) => c.contest === contest);
  if (!chosen) return null;

  const start = () =>
    startTransition(async () => {
      setError(null);
      const res = await startSimulado({ contest, level, foreignLang, extra });
      if (res?.error) {
        setError(res.error);
        setConfirming(false);
      }
    });

  return (
    <Card className="space-y-5">
      <p className="eyebrow">{extra ? "Simulado extra" : "Simulado da semana"}</p>

      {contests.length > 1 ? (
        <label className="block space-y-1.5">
          <span className="text-sm font-semibold">Prova</span>
          <select className={inputCls} value={contest} onChange={(e) => setContest(e.target.value)}>
            {contests.map((c) => (
              <option key={c.contest} value={c.contest}>
                {c.title}
              </option>
            ))}
          </select>
        </label>
      ) : (
        <p className="font-display text-2xl font-bold uppercase">{chosen.title}</p>
      )}

      <fieldset className="space-y-1.5">
        <legend className="flex items-center gap-2 text-sm font-semibold">
          Nível de dificuldade
          <InfoTip align="start" label="O que muda em cada nível">
            Proporção de questões fáceis, médias e difíceis:
            {LEVELS.map((l) => (
              <span key={l} className="block">
                {LEVEL_NAMES[l]}: {LEVEL_MIX[l].join("% / ")}%
              </span>
            ))}
          </InfoTip>
        </legend>
        <div className="grid grid-cols-3 gap-2">
          {LEVELS.map((l) => (
            <button
              key={l}
              type="button"
              aria-pressed={level === l}
              onClick={() => setLevel(l)}
              className={cx(
                "cursor-pointer rounded-xl border px-3 py-2.5 text-sm font-semibold transition",
                level === l ? "border-primary bg-primary-soft text-primary" : "border-border bg-surface hover:border-border-strong",
              )}
            >
              {LEVEL_NAMES[l]}
            </button>
          ))}
        </div>
      </fieldset>

      {chosen.foreign && (
        <label className="block space-y-1.5">
          <span className="text-sm font-semibold">Língua estrangeira</span>
          <select className={inputCls} value={foreignLang} onChange={(e) => setForeignLang(e.target.value as ForeignLang)}>
            <option value="lingua-inglesa">Inglês</option>
            <option value="lingua-espanhola">Espanhol</option>
          </select>
        </label>
      )}

      <p className="text-sm text-muted">
        {chosen.questions} questões · {fmtDuration(chosen.durationMinutes * 60)} de prova
        {chosen.essay ? ` · redação de ${chosen.essay.minLines > 1 ? `${chosen.essay.minLines} a ${chosen.essay.maxLines}` : `até ${chosen.essay.maxLines}`} linhas` : " · sem redação"}
      </p>

      {chosen.essay && (
        <Alert tone="info">
          {extra ? (
            <>
              Você já usou a correção de redação desta semana. Pode fazer este simulado normalmente; a correção da redação dele custa{" "}
              <strong>{extraCorrectionPrice()}</strong>, pagos por Pix na hora de entregar. Sem o pagamento, você entrega e recebe só o
              resultado das questões.
            </>
          ) : (
            <>
              Você tem direito a <strong>uma correção de redação por semana</strong> (a cota renova no sábado). Se quiser, pode fazer
              outros simulados no período, mas neles a correção da redação custa <strong>{extraCorrectionPrice()}</strong>, pagos por
              Pix na hora de entregar a prova.
            </>
          )}
        </Alert>
      )}

      {error && <Alert tone="danger">{error}</Alert>}

      <Button size="lg" onClick={() => setConfirming(true)} disabled={pending}>
        {extra ? "Fazer um simulado extra" : "Começar o simulado"}
      </Button>

      {confirming && isClient && createPortal(
        <div className="fixed inset-0 z-50 flex items-center justify-center bg-black/60 p-4" role="dialog" aria-modal="true" aria-labelledby="confirmar-simulado">
          <Card className="w-full max-w-md space-y-4">
            <h2 id="confirmar-simulado" className="font-display text-2xl font-bold uppercase">
              Começar agora?
            </h2>
            <ul className="list-disc space-y-1.5 pl-5 text-sm">
              <li>O cronômetro de {fmtDuration(chosen.durationMinutes * 60)} não pausa, mesmo se você fechar a página.</li>
              <li>
                {extra
                  ? chosen.essay
                    ? `Simulado extra: a correção da redação custa ${extraCorrectionPrice()}, pagos por Pix na entrega.`
                    : "Simulado extra."
                  : chosen.essay
                    ? "Este é o seu simulado da semana, com a correção da redação incluída."
                    : "Este é o seu simulado da semana."}
              </li>
              <li>
                {chosen.essay
                  ? `A prova e a redação são corrigidas em até ${CORRECTION_BUSINESS_HOURS} horas úteis.`
                  : "O resultado sai assim que você entregar."}
              </li>
            </ul>
            <div className="flex justify-end gap-2">
              <Button variant="secondary" onClick={() => setConfirming(false)} disabled={pending}>
                Voltar
              </Button>
              <Button onClick={start} disabled={pending}>
                {pending ? "Montando a prova..." : "Começar"}
              </Button>
            </div>
          </Card>
        </div>,
        document.body,
      )}
    </Card>
  );
}
