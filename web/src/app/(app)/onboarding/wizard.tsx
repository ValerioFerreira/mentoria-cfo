"use client";

import { AlertTriangle, ArrowLeft, ArrowRight, CalendarDays, Check, ChevronDown, Flame, Gauge, Loader2, Rocket, Sparkles, Zap } from "lucide-react";
import { useEffect, useMemo, useRef, useState, useTransition } from "react";
import { Alert, BLOCK_COLOR, Badge, Button, Card, Count, InfoTip, Progress, Ring, cx } from "@/components/ui";
import { knownFromMarks, type Mark } from "@/lib/anamnesis";
import {
  DEFAULT_ANSWER, EXPERIENCE_OPTIONS, HIT_OPTIONS, LEVEL_LABEL, SELF_OPTIONS, levelFromAnswer,
  type DiagnosticAnswer,
} from "@/lib/diagnostic";
import { addDaysISO, longDate } from "@/lib/plan-time";
import type { WizardInitial } from "@/lib/plan/wizard-defaults";
import { createPlanAction, previewPlan } from "./actions";

export interface WizardItem {
  id: string;
  title: string;
  /** aulas da disciplina que tratam do assunto (o planejador trabalha por aula) */
  aulaIds: string[];
}

export interface WizardSubject {
  id: string;
  name: string;
  block: "I" | "II" | "III";
  examQuestions: number;
  languageGroup: string | null;
  /** assuntos do edital, na ordem do edital */
  items: WizardItem[];
  aulaIds: string[];
  /** a disciplina inclui conteúdo exclusivo do MentorIA sobre pontos do edital */
  hasComplement: boolean;
  /** Combo: questões da disciplina na prova de cada concurso-membro (só os que a cobram) */
  perContest?: Record<string, number>;
  /** Combo: "5 questões no 2º Tenente · 10 no Soldado" */
  questionsLabel?: string;
}

/** Pacote combo: os dois concursos-membro (rótulo curto) e o prioritário padrão. */
export interface WizardCombo {
  members: { contest: string; label: string }[];
  defaultPriority: string;
}

const BANDS = [
  { id: "LEVE", label: "Leve", range: "14 a 21 h por semana", perDay: "≈ 2 a 3 h por dia", min: 14, max: 21, start: 18, Icon: Gauge },
  { id: "MODERADO", label: "Moderado", range: "22 a 28 h por semana", perDay: "≈ 3 a 4 h por dia", min: 22, max: 28, start: 25, Icon: Zap },
  { id: "AVANCADO", label: "Avançado", range: "29 a 50 h por semana", perDay: "≈ 4 a 7 h por dia", min: 29, max: 50, start: 38, Icon: Flame },
] as const;

const BLOCK_NAME = { I: "Bloco I", II: "Bloco II", III: "Bloco III" } as const;
const COMBO_GROUPS = ["both", "oficial", "praca"] as const;
const COMBO_GROUP_BLOCK = { both: "I", oficial: "II", praca: "III" } as const;
const STEPS = ["Disciplinas", "Anamnese", "Tempo", "Revisão"] as const;
const KNOWN_OPTIONS = [
  { value: 0, label: "Nunca vi" },
  { value: 1, label: "Já estudei" },
  { value: 2, label: "Domino" },
] as const;

function perDay(h: number) {
  const v = h / 7;
  const hh = Math.floor(v);
  const mm = Math.round((v - hh) * 60);
  return mm === 0 ? `${hh}h` : `${hh}h${String(mm).padStart(2, "0")}`;
}

type Preview = Awaited<ReturnType<typeof previewPlan>>;
type Marks = Record<string, 1 | 2>;

export function Wizard({ subjects, todayIso, initial, defaultExamDate, examDateUndisclosed, blockNames, combo, examNote }: { subjects: WizardSubject[]; todayIso: string; initial?: WizardInitial | null; defaultExamDate?: string | null; examDateUndisclosed?: boolean; blockNames?: Partial<Record<"I" | "II" | "III", string>>; combo?: WizardCombo; examNote?: string }) {
  const [step, setStep] = useState(0);
  const [priority, setPriority] = useState<string>(() => (combo?.members.some((m) => m.contest === initial?.priority) ? initial!.priority! : combo?.defaultPriority ?? ""));
  const comboLabels = useMemo(() => Object.fromEntries((combo?.members ?? []).map((m) => [m.contest, m.label])), [combo]);
  const priorityArg = combo ? priority : undefined;
  // ao refazer o plano, tudo já vem com as escolhas do plano vigente; sem plano anterior valem os padrões
  const [selected, setSelected] = useState<Set<string>>(() => new Set(initial?.selected ?? subjects.filter((s) => s.id !== "lingua-inglesa").map((s) => s.id)));
  const [unselectedTopics, setUnselectedTopics] = useState<Set<string>>(() => new Set(initial?.unselectedTopics));
  const [hours, setHours] = useState(initial?.hours ?? 38);
  const [examDate, setExamDate] = useState(() => initial?.examDate ?? defaultExamDate ?? addDaysISO(todayIso, 365));
  // início dos estudos: "now" = hoje (calculado no servidor, fuso de Recife) ou uma data da agenda
  const [startMode, setStartMode] = useState<"now" | "date">(initial?.startMode ?? "now");
  const [startPick, setStartPick] = useState(initial?.startPick ?? todayIso);
  const start = startMode === "now" ? "now" : startPick;
  const startValid = startMode === "now" || (startPick >= todayIso && startPick < examDate);
  const [answers, setAnswers] = useState<Record<string, DiagnosticAnswer>>(() => initial?.answers ?? {});
  const [marks, setMarks] = useState<Marks>(() => initial?.marks ?? {});
  const [turbo, setTurbo] = useState(initial?.turbo ?? false);
  const [preview, setPreview] = useState<Preview | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [pending, startTransition] = useTransition();
  const seq = useRef(0);

  const chosen = useMemo(() => subjects.filter((s) => selected.has(s.id)), [subjects, selected]);
  const band = BANDS.find((b) => hours >= b.min && hours <= b.max) ?? BANDS[0];
  const levels = useMemo(
    () => chosen.map((s) => ({ id: s.id, level: levelFromAnswer(answers[s.id] ?? DEFAULT_ANSWER) })),
    [chosen, answers],
  );
  // marcas por assunto viram marcas por aula (o que o planejador entende); só as disciplinas escolhidas entram no cálculo
  const knownChosen = useMemo(() => Object.assign({}, ...chosen.map((s) => knownFromMarks(s, marks))) as Record<string, 1 | 2>, [chosen, marks]);
  const unselectedTopicList = useMemo(() => Array.from(unselectedTopics), [unselectedTopics]);
  const points = chosen.reduce((n, s) => n + s.examQuestions, 0);

  // prévia de cobertura (debounce) sempre que a seleção, as horas, a data, os níveis, a anamnese ou os assuntos desmarcados mudam
  useEffect(() => {
    if (chosen.length === 0 || step < 2) return;
    const id = ++seq.current;
    const t = setTimeout(async () => {
      const r = await previewPlan({
        subjects: levels,
        hoursPerWeek: hours,
        examDate,
        start,
        known: knownChosen,
        turbo,
        unselectedTopicIds: unselectedTopicList,
        priority: priorityArg,
      });
      if (id === seq.current) setPreview(r);
    }, 350);
    return () => clearTimeout(t);
  }, [chosen.length, levels, hours, examDate, start, knownChosen, step, turbo, unselectedTopicList, priorityArg]);

  function toggle(s: WizardSubject) {
    setSelected((prev) => {
      const next = new Set(prev);
      if (next.has(s.id)) {
        next.delete(s.id);
      } else {
        next.add(s.id);
        // Ao selecionar uma disciplina, todos os seus assuntos vêm pré-selecionados por default
        setUnselectedTopics((uPrev) => {
          const uNext = new Set(uPrev);
          for (const it of s.items) uNext.delete(it.id);
          return uNext;
        });
        if (s.languageGroup) {
          for (const o of subjects) {
            if (o.languageGroup === s.languageGroup && o.id !== s.id) {
              next.delete(o.id);
            }
          }
        }
      }
      return next;
    });
  }

  function toggleTopic(topicId: string) {
    setUnselectedTopics((prev) => {
      const next = new Set(prev);
      if (next.has(topicId)) next.delete(topicId);
      else next.add(topicId);
      return next;
    });
  }

  function setAllTopics(s: WizardSubject, selectAll: boolean) {
    setUnselectedTopics((prev) => {
      const next = new Set(prev);
      for (const it of s.items) {
        if (selectAll) next.delete(it.id);
        else next.add(it.id);
      }
      return next;
    });
  }

  const setAnswer = (id: string, patch: Partial<DiagnosticAnswer>) =>
    setAnswers((a) => ({ ...a, [id]: { ...(a[id] ?? DEFAULT_ANSWER), ...patch } }));
  const setMark = (itemId: string, v: Mark) =>
    setMarks((m) => {
      const next = { ...m };
      if (v === 0) delete next[itemId];
      else next[itemId] = v;
      return next;
    });
  const setMarkAll = (s: WizardSubject, v: Mark) =>
    setMarks((m) => {
      const next = { ...m };
      for (const i of s.items) {
        if (v === 0) delete next[i.id];
        else next[i.id] = v;
      }
      return next;
    });

  function submit() {
    setError(null);
    startTransition(async () => {
      const res = await createPlanAction({
        subjects: levels,
        hoursPerWeek: hours,
        examDate,
        start,
        known: knownChosen,
        turbo,
        unselectedTopicIds: unselectedTopicList,
        marks,
        priority: priorityArg,
        diagnostics: answers,
      });
      if (res?.error) setError(res.error);
    });
  }

  const goStep = (n: number) => {
    setStep(Math.max(0, Math.min(STEPS.length - 1, n)));
    window.scrollTo({ top: 0 });
  };
  const canNext = step === 0 ? chosen.length > 0 : true;
  const langs = subjects.filter((s) => s.languageGroup);
  const others = subjects.filter((s) => !s.languageGroup);
  // blocos da prova; no combo, grupos pelo que cada concurso cobra
  const groupKeys: readonly string[] = combo ? COMBO_GROUPS : ["I", "II", "III"];
  const langGroup = combo ? "oficial" : "I";
  const groupOf = (s: WizardSubject): string => {
    if (!combo) return s.block;
    const hit = combo.members.filter((m) => (s.perContest?.[m.contest] ?? 0) > 0);
    return hit.length > 1 ? "both" : hit[0]?.contest === combo.members[0].contest ? "oficial" : "praca";
  };
  const groupColor = (g: string) => BLOCK_COLOR[(COMBO_GROUP_BLOCK as Record<string, "I" | "II" | "III">)[g] ?? (g as "I" | "II" | "III")];
  const groupName = (g: string) => {
    if (!combo) return blockNames?.[g as "I" | "II" | "III"] ?? BLOCK_NAME[g as "I" | "II" | "III"];
    return g === "both" ? "Comuns aos dois concursos" : `Só ${comboLabels[g === "oficial" ? combo.members[0].contest : combo.members[1].contest]}`;
  };

  return (
    <div className="mx-auto max-w-3xl space-y-8">
      {/* etapas */}
      <div>
        <ol className="flex items-center" aria-label="Etapas">
          {STEPS.map((label, i) => {
            const past = i < step;
            const on = i === step;
            return (
              <li key={label} className={cx("flex items-center", i < STEPS.length - 1 && "flex-1")} aria-current={on ? "step" : undefined}>
                <span className="flex items-center gap-2.5">
                  <span
                    className={cx(
                      "flex h-9 w-9 items-center justify-center rounded-full border-2 font-display text-lg font-bold transition-all duration-300",
                      past && "border-ok bg-ok text-white",
                      on && "border-primary bg-primary text-on-primary shadow-[0_8px_18px_-8px_var(--primary)]",
                      !past && !on && "border-border-strong bg-surface text-muted",
                    )}
                  >
                    {past ? <Check className="pop h-4 w-4" strokeWidth={3} aria-hidden /> : i + 1}
                  </span>
                  <span className={cx("hidden text-sm font-semibold sm:inline", on ? "text-text" : "text-muted")}>{label}</span>
                </span>
                {i < STEPS.length - 1 && (
                  <span className="mx-3 h-0.5 flex-1 overflow-hidden rounded-full bg-surface-3">
                    <span className="block h-full bg-ok transition-[width] duration-500" style={{ width: past ? "100%" : "0%" }} />
                  </span>
                )}
              </li>
            );
          })}
        </ol>
      </div>

      <div key={step} className="page-in">
        {step === 0 && (
          <section className="space-y-6" aria-labelledby="t0">
            <div>
              <h1 id="t0" className="flex items-center gap-3 font-display text-4xl font-bold uppercase leading-none sm:text-5xl">
                Quais disciplinas entram na missão?
                <InfoTip align="start">{examNote ?? "A prova tem 70 questões. Em Língua Estrangeira você faz Inglês ou Espanhol."}</InfoTip>
              </h1>
            </div>
            {combo && (
              <Card className="space-y-3">
                <p className="flex items-center gap-2 text-sm font-semibold">
                  Qual concurso é a sua prioridade?
                  <InfoTip align="start">Se o tempo não der para tudo, o concurso prioritário é mais atendido: cada questão dele vale o dobro na divisão das horas. O outro concurso continua no plano, inclusive nas disciplinas que só ele cobra.</InfoTip>
                </p>
                <div role="radiogroup" aria-label="Concurso prioritário" className="grid gap-2 sm:grid-cols-2">
                  {combo.members.map((m) => {
                    const on = priority === m.contest;
                    return (
                      <button key={m.contest} type="button" role="radio" aria-checked={on} onClick={() => setPriority(m.contest)}
                        className={cx("cursor-pointer rounded-xl border-2 p-3 text-left transition duration-200", on ? "border-primary bg-primary-soft" : "border-border bg-surface hover:border-border-strong")}>
                        <span className="block text-sm font-semibold">{m.label}</span>
                        <span className="block text-xs text-muted">{on ? "Prioridade" : "Também no plano"}</span>
                      </button>
                    );
                  })}
                </div>
              </Card>
            )}
            <div className="flex flex-wrap items-center gap-2 text-sm">
              <Button variant="secondary" size="sm" onClick={() => setSelected(new Set(subjects.filter((s) => s.id !== "lingua-inglesa").map((s) => s.id)))}>Selecionar todas</Button>
              <Button variant="ghost" size="sm" onClick={() => setSelected(new Set())}>Limpar</Button>
              <span className="ml-auto font-semibold text-muted tabular"><strong className="font-display text-xl text-text">{chosen.length}</strong> escolhidas · {combo ? combo.members.map((m, i) => (<span key={m.contest}>{i > 0 && " · "}<strong className="font-display text-xl text-text">{chosen.reduce((n, s) => n + (s.perContest?.[m.contest] ?? 0), 0)}</strong> questões no {m.label}</span>)) : <><strong className="font-display text-xl text-text">{points}</strong> questões da prova</>}</span>
            </div>
            {groupKeys.filter((b) => others.some((s) => groupOf(s) === b) || (b === langGroup && langs.length > 0)).map((b) => (
              <fieldset key={b} className="space-y-2.5">
                <legend className="mb-1 flex items-center gap-2 font-display text-xl font-bold uppercase tracking-wide">
                  <span className="h-3 w-3 rounded-[4px]" style={{ background: groupColor(b) }} aria-hidden />
                  {groupName(b)}
                </legend>
                <div className="grid gap-2.5 sm:grid-cols-2">
                  {others.filter((s) => groupOf(s) === b).map((s) => (
                    <SubjectCard
                      key={s.id}
                      s={s}
                      on={selected.has(s.id)}
                      onToggle={() => toggle(s)}
                      unselectedTopics={unselectedTopics}
                      onToggleTopic={toggleTopic}
                      onSetAllTopics={(selectAll) => setAllTopics(s, selectAll)}
                    />
                  ))}
                  {b === langGroup && langs.length > 0 && (
                    <Card className={cx("p-4 transition sm:col-span-2 space-y-3", langs.some((l) => selected.has(l.id)) && "border-primary")}>
                      <div className="flex flex-wrap items-center justify-between gap-3">
                        <div>
                          <p className="font-semibold">Língua Estrangeira</p>
                          <p className="text-xs text-muted">5 questões · escolha uma</p>
                        </div>
                        <div className="flex gap-1 rounded-xl bg-surface-3 p-1" role="group" aria-label="Língua estrangeira">
                          {langs.map((l) => (
                            <button
                              key={l.id}
                              type="button"
                              aria-pressed={selected.has(l.id)}
                              onClick={() => toggle(l)}
                              className={cx("cursor-pointer rounded-lg px-4 py-2 text-sm font-semibold transition", selected.has(l.id) ? "bg-surface text-primary shadow-card" : "text-muted hover:text-text")}
                            >
                              {l.id === "lingua-inglesa" ? "Inglês" : "Espanhol"}
                              <span className="ml-2 text-xs font-normal text-muted">{l.items.length} assuntos</span>
                            </button>
                          ))}
                        </div>
                      </div>
                      {langs.filter((l) => selected.has(l.id)).map((activeLang) => (
                        <LanguageTopicsExpansion
                          key={activeLang.id}
                          s={activeLang}
                          unselectedTopics={unselectedTopics}
                          onToggleTopic={toggleTopic}
                          onSetAllTopics={(selectAll) => setAllTopics(activeLang, selectAll)}
                        />
                      ))}
                    </Card>
                  )}
                </div>
              </fieldset>
            ))}
          </section>
        )}

        {step === 1 && (
          <section className="space-y-6" aria-labelledby="t1">
            <h1 id="t1" className="flex items-center gap-3 font-display text-4xl font-bold uppercase leading-none sm:text-5xl">
              O que você já estudou?
              <InfoTip align="start">
                A anamnese vem antes do tempo porque define quanto do edital já está encaminhado. Quem estuda uma disciplina com mais bagagem lê e revisa mais rápido, e assuntos marcados como dominados saem do plano (voltam só nas revisões finais). Se preferir, pule: assumimos que tudo é novo.
              </InfoTip>
            </h1>
            <div className="space-y-3">
              {chosen.map((s) => {
                const a = answers[s.id] ?? DEFAULT_ANSWER;
                const lvl = levelFromAnswer(a);
                const activeItems = s.items.filter((x) => !unselectedTopics.has(x.id));
                const studied = activeItems.filter((x) => marks[x.id] === 1).length;
                const mastered = activeItems.filter((x) => marks[x.id] === 2).length;
                return (
                  <Card key={s.id} className="relative space-y-3.5 overflow-hidden p-4 pl-6">
                    <span className="absolute inset-y-0 left-0 w-1.5" style={{ background: BLOCK_COLOR[s.block] }} aria-hidden />
                    <div className="flex items-center justify-between gap-2">
                      <h2 className="font-display text-2xl font-bold uppercase tracking-wide">{s.name}</h2>
                      <Badge tone={lvl >= 2 ? "ok" : "neutral"}>{LEVEL_LABEL[lvl]}</Badge>
                    </div>
                    <ChipRow label="Experiência" value={a.experience} options={EXPERIENCE_OPTIONS.map((o) => ({ value: o.value, label: o.label }))} onChange={(v) => setAnswer(s.id, { experience: v })} />
                    <ChipRow label="Como você se avalia?" value={a.self} options={SELF_OPTIONS} onChange={(v) => setAnswer(s.id, { self: v })} />
                    <ChipRow label="Acerto recente em questões" value={a.hitRate} options={HIT_OPTIONS} onChange={(v) => setAnswer(s.id, { hitRate: v })} />
                    {activeItems.length > 0 && (
                      <AssuntoChecklist items={activeItems} marks={marks} onSet={setMark} onAll={(v) => setMarkAll(s, v)} summary={studied + mastered > 0 ? `${studied} já estudei · ${mastered} domino` : `${activeItems.length} assuntos`} />
                    )}
                  </Card>
                );
              })}
            </div>
          </section>
        )}

        {step === 2 && (
          <section className="space-y-6" aria-labelledby="t2">
            <h1 id="t2" className="flex items-center gap-3 font-display text-4xl font-bold uppercase leading-none sm:text-5xl">
              Quanto tempo por semana?
              <InfoTip align="start">Média semanal considerando os 7 dias. Reservamos 10% de folga para imprevistos e o domingo fica mais leve.</InfoTip>
            </h1>
            <div className="grid gap-3 sm:grid-cols-3">
              {BANDS.map((b) => {
                const on = band.id === b.id;
                return (
                  <button
                    key={b.id}
                    type="button"
                    aria-pressed={on}
                    onClick={() => setHours(b.start)}
                    className={cx("cursor-pointer rounded-2xl border-2 p-4 text-left transition duration-200 hover:-translate-y-0.5", on ? "border-primary bg-primary-soft shadow-lift" : "border-border bg-surface shadow-card hover:border-border-strong")}
                  >
                    <b.Icon className={cx("h-6 w-6", on ? "text-primary" : "text-muted")} aria-hidden />
                    <p className="mt-2 font-display text-3xl font-bold uppercase leading-none">{b.label}</p>
                    <p className="mt-1 text-sm">{b.range}</p>
                    <p className="text-xs text-muted">{b.perDay}</p>
                  </button>
                );
              })}
            </div>
            <Card className="space-y-4">
              <div className="flex items-end justify-between">
                <label htmlFor="hours" className="text-sm font-semibold">Horas por semana</label>
                <span className="text-right"><span className="font-display text-6xl font-bold leading-none tabular">{hours}</span><span className="font-display text-2xl font-bold text-muted"> h</span><br /><span className="text-xs text-muted">≈ {perDay(hours)} por dia</span></span>
              </div>
              <input id="hours" type="range" min={band.min} max={band.max} value={hours} onChange={(e) => setHours(Number(e.target.value))} className="h-2 w-full cursor-pointer accent-[var(--primary)]" />
              <div className="flex justify-between text-xs font-semibold text-muted tabular"><span>{band.min} h</span><span>{band.max} h</span></div>
            </Card>
            <HeavyWorkloadDisclaimer hours={hours} onGoToDisciplines={() => goStep(0)} />
            <PreviewBox preview={preview} subjects={chosen} hours={hours} onUseHours={setHours} contestLabels={comboLabels} />
            <TurboOption preview={preview} on={turbo} onChange={setTurbo} />
          </section>
        )}

        {step === 3 && (
          <section className="space-y-6" aria-labelledby="t3">
            <h1 id="t3" className="flex items-center gap-3 font-display text-4xl font-bold uppercase leading-none sm:text-5xl">
              Confira e gere o plano
              <InfoTip align="start">Escolha quando começar: o plano conta o primeiro dia como o dia de início e distribui as horas só pelos dias que restam na primeira semana. Você pode refazê-lo quando quiser.</InfoTip>
            </h1>
            <Card className="space-y-4">
              <div className="flex flex-wrap items-center gap-x-8 gap-y-3 text-sm">
                <span><strong className="font-display text-3xl tabular">{hours} h</strong> <span className="text-muted">por semana ({band.label})</span></span>
                {examDateUndisclosed ? (
                  <span className="flex items-center gap-2 font-semibold">
                    Ciclo do edital
                    {preview && "ok" in preview && preview.cycleEnd && (
                      <span className="font-normal text-muted">até {preview.cycleEnd.split("-").reverse().join("/")}</span>
                    )}
                    <InfoTip align="start">
                      A data da prova ainda não foi divulgada. O plano cobre todo o edital e, ao terminar, recomeça. Quando a data for definida, o plano é refeito até a prova.
                    </InfoTip>
                  </span>
                ) : (
                  <label className="flex items-center gap-2 font-semibold">
                    Data da prova
                    <input type="date" value={examDate} onChange={(e) => setExamDate(e.target.value)} className="rounded-lg border border-border bg-surface px-2.5 py-1.5 text-sm font-normal" />
                  </label>
                )}
              </div>
              {combo && <p className="text-sm"><span className="text-muted">Prioridade:</span> <strong>{comboLabels[priority]}</strong></p>}
              <ul className="flex flex-wrap gap-2">
                {chosen.map((s) => (
                  <li key={s.id}><Badge className="!py-1">{s.name} · {LEVEL_LABEL[levels.find((l) => l.id === s.id)!.level]}</Badge></li>
                ))}
              </ul>
            </Card>
            <Card className="space-y-3">
              <div className="flex items-center gap-2 text-sm font-semibold">
                <CalendarDays className="h-4 w-4 text-primary" aria-hidden />
                Início dos estudos
                <InfoTip align="start">&quot;Imediatamente&quot; usa a data de hoje no horário de Recife e conta hoje como o primeiro dia. Se escolher uma data, a primeira semana terá só os dias a partir dela.</InfoTip>
              </div>
              <div role="radiogroup" aria-label="Início dos estudos" className="grid gap-2 sm:grid-cols-2">
                {([["now", "Começar imediatamente", longDate(todayIso)], ["date", "Escolher uma data", "Abra a agenda e selecione o dia"]] as const).map(([id, title, sub]) => {
                  const on = startMode === id;
                  return (
                    <button key={id} type="button" role="radio" aria-checked={on} onClick={() => setStartMode(id)}
                      className={cx("cursor-pointer rounded-xl border-2 p-3 text-left transition duration-200", on ? "border-primary bg-primary-soft" : "border-border bg-surface hover:border-border-strong")}>
                      <span className="block text-sm font-semibold">{title}</span>
                      <span className="block text-xs text-muted">{sub}</span>
                    </button>
                  );
                })}
              </div>
              {startMode === "date" && (
                <label className="flex flex-wrap items-center gap-2 text-sm font-semibold">
                  Data de início
                  <input type="date" value={startPick} min={todayIso} max={examDate} onChange={(e) => setStartPick(e.target.value)} className="rounded-lg border border-border bg-surface px-2.5 py-1.5 text-sm font-normal" />
                  {!startValid && <span className="text-xs font-normal text-danger">Escolha uma data entre hoje e a prova.</span>}
                </label>
              )}
            </Card>
            <HeavyWorkloadDisclaimer hours={hours} onGoToDisciplines={() => goStep(0)} />
            <PreviewBox preview={preview} subjects={chosen} hours={hours} detailed contestLabels={comboLabels} />
            <TurboOption preview={preview} on={turbo} onChange={setTurbo} />
            {error && <Alert tone="danger">{error}</Alert>}
          </section>
        )}
      </div>

      <div className="flex items-center justify-between border-t border-border pt-5">
        <Button variant="ghost" onClick={() => goStep(step - 1)} disabled={step === 0 || pending}>
          <ArrowLeft className="h-4 w-4" aria-hidden />
          Voltar
        </Button>
        {step < STEPS.length - 1 ? (
          <Button size="lg" onClick={() => goStep(step + 1)} disabled={!canNext}>
            Continuar
            <ArrowRight className="h-5 w-5" aria-hidden />
          </Button>
        ) : (
          <Button size="lg" onClick={submit} disabled={pending || chosen.length === 0 || !startValid}>
            {pending ? <Loader2 className="h-5 w-5 animate-spin" aria-hidden /> : <Rocket className="h-5 w-5" aria-hidden />}
            {pending ? "Gerando plano…" : "Gerar meu plano"}
          </Button>
        )}
      </div>
    </div>
  );
}

function HeavyWorkloadDisclaimer({ hours, onGoToDisciplines }: { hours: number; onGoToDisciplines: () => void }) {
  if (hours / 7 <= 4.5) return null;
  return (
    <div className="rounded-2xl border border-amber-500/40 bg-amber-50 p-4 text-sm text-amber-950 shadow-xs dark:border-amber-500/30 dark:bg-amber-500/10 dark:text-amber-100">
      <p className="flex items-center gap-2 font-display text-base font-bold uppercase text-amber-800 dark:text-amber-400">
        <AlertTriangle className="h-4 w-4 shrink-0 text-amber-700 dark:text-amber-400" aria-hidden />
        Atenção à carga horária
      </p>
      <p className="mt-1 leading-relaxed text-amber-900 dark:text-amber-200/90">
        A sua carga diária de estudos está bem elevada, considere remover alguns assuntos que você já domina na{" "}
        <button
          type="button"
          onClick={onGoToDisciplines}
          className="cursor-pointer font-bold text-amber-950 underline hover:text-amber-800 dark:text-amber-300 dark:hover:text-amber-100"
        >
          seção &quot;Disciplinas&quot;
        </button>{" "}
        para que seu planejamento foque no que você precisa mais.
      </p>
    </div>
  );
}

function SubjectCard({
  s,
  on,
  onToggle,
  unselectedTopics,
  onToggleTopic,
  onSetAllTopics,
}: {
  s: WizardSubject;
  on: boolean;
  onToggle: () => void;
  unselectedTopics: Set<string>;
  onToggleTopic: (id: string) => void;
  onSetAllTopics: (selectAll: boolean) => void;
}) {
  const [expanded, setExpanded] = useState(false);
  const selectedCount = s.items.filter((it) => !unselectedTopics.has(it.id)).length;

  return (
    <div
      className={cx(
        "relative overflow-hidden rounded-2xl border-2 transition duration-200",
        on ? "border-primary bg-primary-soft/50 shadow-lift" : "border-border bg-surface shadow-card hover:border-border-strong",
      )}
    >
      <span className="absolute inset-y-0 left-0 w-1.5" style={{ background: BLOCK_COLOR[s.block] }} aria-hidden />
      <div className="p-4 pl-5">
        <div className="flex items-start justify-between gap-2">
          <button
            type="button"
            role="checkbox"
            aria-checked={on}
            onClick={onToggle}
            className="flex-1 cursor-pointer text-left"
          >
            <p className="font-semibold leading-snug">{s.name}</p>
            <p className="mt-1 text-xs text-muted tabular">
              {s.questionsLabel ?? `${s.examQuestions} ${s.examQuestions === 1 ? "questão" : "questões"} na prova`} · {selectedCount} de {s.items.length} assuntos
            </p>
            {s.hasComplement && (
              <p className="mt-1 flex items-center gap-1 text-xs font-medium text-gold-text">
                <Sparkles className="h-3 w-3" aria-hidden />
                Inclui conteúdo exclusivo do MentorIA
              </p>
            )}
          </button>
          <div className="flex items-center gap-1.5">
            {on && s.items.length > 0 && (
              <button
                type="button"
                onClick={() => setExpanded((v) => !v)}
                className="cursor-pointer rounded-lg p-1.5 text-muted hover:bg-surface-3 hover:text-text transition"
                title={expanded ? "Recolher assuntos" : "Expandir assuntos do edital"}
                aria-label={expanded ? "Recolher assuntos" : "Expandir assuntos do edital"}
              >
                <ChevronDown className={cx("h-4 w-4 transition-transform", expanded && "rotate-180")} aria-hidden />
              </button>
            )}
            <button
              type="button"
              role="checkbox"
              aria-checked={on}
              onClick={onToggle}
              className={cx(
                "flex h-5 w-5 shrink-0 cursor-pointer items-center justify-center rounded-md border-2 transition",
                on ? "border-primary bg-primary text-on-primary" : "border-border-strong",
              )}
            >
              {on && <Check className="pop h-3 w-3" strokeWidth={4} aria-hidden />}
            </button>
          </div>
        </div>

        {on && s.items.length > 0 && (
          <div className="mt-2.5 flex items-center justify-between border-t border-border/60 pt-2 text-xs">
            <button
              type="button"
              onClick={() => setExpanded((v) => !v)}
              className="flex items-center gap-1 font-semibold text-primary hover:underline cursor-pointer"
            >
              {expanded ? "Ocultar assuntos do edital" : "Personalizar assuntos do edital"}
              <ChevronDown className={cx("h-3.5 w-3.5 transition-transform", expanded && "rotate-180")} aria-hidden />
            </button>
            <span className="text-muted tabular">{selectedCount}/{s.items.length} ativos</span>
          </div>
        )}
      </div>

      {on && expanded && s.items.length > 0 && (
        <div className="space-y-2 border-t border-border bg-surface/90 p-4 pl-5">
          <div className="flex flex-wrap items-center justify-between gap-2">
            <span className="text-xs font-semibold text-muted">Assuntos previstos no edital:</span>
            <div className="flex gap-1.5">
              <Button variant="ghost" size="sm" onClick={() => onSetAllTopics(true)} className="!h-6 !text-[11px] !px-2">Marcar todos</Button>
              <Button variant="ghost" size="sm" onClick={() => onSetAllTopics(false)} className="!h-6 !text-[11px] !px-2 text-danger hover:text-danger">Desmarcar todos</Button>
            </div>
          </div>
          <ul className="max-h-60 divide-y divide-border/60 overflow-y-auto pr-1 text-xs">
            {s.items.map((it) => {
              const isSelected = !unselectedTopics.has(it.id);
              return (
                <li key={it.id} className="flex items-center justify-between gap-2 py-1.5">
                  <label className="flex flex-1 cursor-pointer items-center gap-2">
                    <input
                      type="checkbox"
                      checked={isSelected}
                      onChange={() => onToggleTopic(it.id)}
                      className="h-3.5 w-3.5 shrink-0 rounded accent-[var(--primary)] cursor-pointer"
                    />
                    <span className={cx("leading-snug", isSelected ? "text-text font-medium" : "text-muted line-through")}>
                      {it.title}
                    </span>
                  </label>
                </li>
              );
            })}
          </ul>
        </div>
      )}
    </div>
  );
}

function LanguageTopicsExpansion({
  s,
  unselectedTopics,
  onToggleTopic,
  onSetAllTopics,
}: {
  s: WizardSubject;
  unselectedTopics: Set<string>;
  onToggleTopic: (id: string) => void;
  onSetAllTopics: (selectAll: boolean) => void;
}) {
  const [expanded, setExpanded] = useState(false);
  const selectedCount = s.items.filter((it) => !unselectedTopics.has(it.id)).length;
  if (s.items.length === 0) return null;

  return (
    <div className="rounded-xl border border-border/80 bg-surface/60 overflow-hidden text-xs">
      <div className="flex items-center justify-between px-3.5 py-2">
        <button
          type="button"
          onClick={() => setExpanded((v) => !v)}
          className="flex items-center gap-1.5 font-semibold text-primary hover:underline cursor-pointer"
        >
          {expanded ? "Ocultar assuntos do edital de Língua Estrangeira" : "Personalizar assuntos do edital de Língua Estrangeira"}
          <ChevronDown className={cx("h-3.5 w-3.5 transition-transform", expanded && "rotate-180")} aria-hidden />
        </button>
        <span className="text-muted tabular">{selectedCount}/{s.items.length} ativos</span>
      </div>
      {expanded && (
        <div className="space-y-2 border-t border-border/60 bg-surface/90 p-3.5">
          <div className="flex flex-wrap items-center justify-between gap-2">
            <span className="text-xs font-semibold text-muted">Assuntos previstos no edital:</span>
            <div className="flex gap-1.5">
              <Button variant="ghost" size="sm" onClick={() => onSetAllTopics(true)} className="!h-6 !text-[11px] !px-2">Marcar todos</Button>
              <Button variant="ghost" size="sm" onClick={() => onSetAllTopics(false)} className="!h-6 !text-[11px] !px-2 text-danger hover:text-danger">Desmarcar todos</Button>
            </div>
          </div>
          <ul className="max-h-52 divide-y divide-border/60 overflow-y-auto pr-1 text-xs">
            {s.items.map((it) => {
              const isSelected = !unselectedTopics.has(it.id);
              return (
                <li key={it.id} className="flex items-center justify-between gap-2 py-1.5">
                  <label className="flex flex-1 cursor-pointer items-center gap-2">
                    <input
                      type="checkbox"
                      checked={isSelected}
                      onChange={() => onToggleTopic(it.id)}
                      className="h-3.5 w-3.5 shrink-0 rounded accent-[var(--primary)] cursor-pointer"
                    />
                    <span className={cx("leading-snug", isSelected ? "text-text font-medium" : "text-muted line-through")}>
                      {it.title}
                    </span>
                  </label>
                </li>
              );
            })}
          </ul>
        </div>
      )}
    </div>
  );
}

function ChipRow<T extends string | number>({ label, value, options, onChange }: { label: string; value: T; options: { value: T; label: string }[]; onChange: (v: T) => void }) {
  return (
    <div>
      <p className="mb-1.5 text-xs font-semibold text-muted">{label}</p>
      <div className="flex flex-wrap gap-1.5" role="group" aria-label={label}>
        {options.map((o) => (
          <button
            key={String(o.value)}
            type="button"
            aria-pressed={o.value === value}
            onClick={() => onChange(o.value)}
            className={cx("cursor-pointer rounded-full border px-3.5 py-1.5 text-xs font-semibold transition active:scale-95", o.value === value ? "border-primary bg-primary text-on-primary shadow-[0_6px_14px_-8px_var(--primary)]" : "border-border bg-surface text-muted hover:border-border-strong hover:text-text")}
          >
            {o.label}
          </button>
        ))}
      </div>
    </div>
  );
}

/** Assuntos do edital da disciplina: o aluno marca o que nunca viu, já estudou ou domina. */
function AssuntoChecklist({ items, marks, onSet, onAll, summary }: { items: WizardItem[]; marks: Marks; onSet: (id: string, v: Mark) => void; onAll: (v: Mark) => void; summary: string }) {
  const [open, setOpen] = useState(false);
  if (items.length === 0) return null;
  return (
    <div className="rounded-xl border border-border bg-surface-2/60">
      <button type="button" onClick={() => setOpen((v) => !v)} aria-expanded={open} className="flex w-full cursor-pointer items-center justify-between gap-3 px-3.5 py-2.5 text-left text-sm font-semibold">
        <span>Conteúdos que você já estudou <span className="ml-1 text-xs font-normal text-muted">({summary})</span></span>
        <ChevronDown className={cx("h-4 w-4 text-muted transition-transform", open && "rotate-180")} aria-hidden />
      </button>
      {open && (
        <div className="swap-in space-y-2 border-t border-border px-3.5 py-3">
          <div className="flex flex-wrap gap-1.5">
            <Button variant="secondary" size="sm" onClick={() => onAll(1)}>Todos: já estudei</Button>
            <Button variant="secondary" size="sm" onClick={() => onAll(2)}>Todos: domino</Button>
            <Button variant="ghost" size="sm" onClick={() => onAll(0)}>Limpar</Button>
          </div>
          <ul className="max-h-[28rem] divide-y divide-border overflow-y-auto pr-1">
            {items.map((it) => {
              const v = (marks[it.id] ?? 0) as Mark;
              return (
                <li key={it.id} className="flex flex-wrap items-center justify-between gap-x-3 gap-y-1.5 py-2">
                  <span className="min-w-0 flex-1 text-sm">{it.title}</span>
                  <span className="flex shrink-0 gap-0.5 rounded-lg bg-surface-3 p-0.5" role="group" aria-label={it.title}>
                    {KNOWN_OPTIONS.map((o) => (
                      <button
                        key={o.value}
                        type="button"
                        aria-pressed={v === o.value}
                        onClick={() => onSet(it.id, o.value)}
                        className={cx("cursor-pointer rounded-md px-2.5 py-1 text-xs font-semibold transition", v === o.value ? (o.value === 2 ? "bg-ok text-white shadow-card" : o.value === 1 ? "bg-surface text-primary shadow-card" : "bg-surface text-text shadow-card") : "text-muted hover:text-text")}
                      >
                        {o.label}
                      </button>
                    ))}
                  </span>
                </li>
              );
            })}
          </ul>
        </div>
      )}
    </div>
  );
}

function PreviewBox({ preview, subjects, hours, detailed, onUseHours, contestLabels }: { preview: Preview | null; subjects: WizardSubject[]; hours: number; detailed?: boolean; onUseHours?: (h: number) => void; contestLabels?: Record<string, string> }) {
  if (!preview) return <Card className="flex items-center gap-3 text-sm text-muted"><Loader2 className="h-4 w-4 animate-spin" aria-hidden />Calculando cobertura estimada…</Card>;
  if ("error" in preview) return <Alert tone="danger">{preview.error}</Alert>;
  const pct = Math.round(preview.coverageSelected * 100);
  const need = preview.fullEditalHoursPerWeek;
  const fits = need <= 50;
  return (
    <Card tone="ink" className="space-y-4">
      <div className="flex flex-wrap items-center gap-6">
        <Ring value={preview.coverageSelected} size={112} stroke={12} color="var(--gold)" track="rgb(255 255 255 / 0.12)" label={`Cobertura estimada do edital: ${pct}%`}>
          <span className="font-display text-4xl font-bold leading-none"><Count value={pct} suffix="%" /></span>
        </Ring>
        <div className="min-w-[min(14rem,100%)] flex-1 space-y-1.5">
          <p className="eyebrow flex items-center gap-1.5 !text-on-ink-muted">
            Cobertura estimada do edital
            <InfoTip align="start">
              Parte do edital das {subjects.length} disciplinas que o plano faz você estudar em {preview.totalWeeks} semanas (≈ {preview.capacityHours} h de conteúdo), levando em conta o que você já estudou. Ver o edital inteiro (cada aula com Teoria, Revisão curta, Fixação e Questões) exige ≈ {need} h por semana com o seu perfil.
            </InfoTip>
          </p>
          <p className="text-sm text-on-ink-muted">
            {pct >= 99
              ? "Com esse tempo, o plano fecha o edital inteiro."
              : fits
                ? <>Para fechar o edital inteiro: <strong className="text-on-ink">≈ {need} h por semana</strong> ({perDay(need)} por dia).</>
                : <>Fechar tudo exigiria ≈ {need} h por semana; o plano prioriza o que mais vale na prova.</>}
          </p>
          {pct < 99 && fits && onUseHours && hours < need && (
            <Button variant="onInk" size="sm" onClick={() => onUseHours(need)}>Usar {need} h por semana</Button>
          )}
        </div>
      </div>

      {preview.contests && contestLabels && (
        <ul className="grid gap-x-8 gap-y-2.5 text-sm sm:grid-cols-2">
          {preview.contests.map((c) => (
            <li key={c.contest} className="space-y-1">
              <div className="flex items-center justify-between gap-3">
                <span className="truncate">{contestLabels[c.contest] ?? c.contest}</span>
                <span className="tabular text-on-ink-muted">{Math.round(c.selected * 100)}% do edital</span>
              </div>
              <Progress value={c.selected} size="sm" color="var(--gold)" label={`Cobertura do ${contestLabels[c.contest] ?? c.contest}`} className="!bg-white/10" />
            </li>
          ))}
        </ul>
      )}

      {pct < 100 && (
        <div className="rounded-xl border border-white/15 bg-white/5 p-3.5 text-xs leading-relaxed text-on-ink-muted">
          <strong className="text-on-ink">Não se preocupe se você não fechar todo o edital!</strong> O sistema recalcula seu planejamento para que as disciplinas mais importantes sejam priorizadas, garantindo o máximo de aproveitamento do seu estudo!
        </div>
      )}

      {detailed && (
        <ul className="grid gap-x-8 gap-y-2.5 text-sm sm:grid-cols-2">
          {preview.subjects.map((p) => (
            <li key={p.id} className="space-y-1">
              <div className="flex items-center justify-between gap-3">
                <span className="truncate">{subjects.find((s) => s.id === p.id)?.name}</span>
                <span className="tabular text-on-ink-muted">{Math.round(p.hours)} h · {Math.round(p.coverage * 100)}%</span>
              </div>
              <Progress value={p.coverage} size="sm" color="var(--gold)" label={`Cobertura de ${subjects.find((s) => s.id === p.id)?.name}`} className="!bg-white/10" />
            </li>
          ))}
        </ul>
      )}
    </Card>
  );
}

/** Aparece só quando o planejamento (sem Turbo) cobre menos de 80% do edital: oferece trocar as aulas de menor valor por uma versão enxuta (Teoria condensada + caderno curto). */
function TurboOption({ preview, on, onChange }: { preview: Preview | null; on: boolean; onChange: (v: boolean) => void }) {
  if (!preview || "error" in preview || preview.coverageWithoutTurbo >= 0.8) return null;
  return (
    <Card tone={on ? "ink" : undefined} className="space-y-4">
      <label className="flex cursor-pointer items-start gap-3">
        <input type="checkbox" checked={on} onChange={(e) => onChange(e.target.checked)} className="mt-1 h-5 w-5 shrink-0 cursor-pointer accent-[var(--primary)]" />
        <span className="min-w-0 space-y-1.5">
          <span className="flex items-center gap-2 font-display text-2xl font-bold uppercase leading-none">
            <Zap className="h-5 w-5 text-gold" aria-hidden />
            Permitir Modo Turbo
          </span>
          <span className={cx("block text-sm leading-relaxed", on ? "text-on-ink-muted" : "text-muted")}>
            E agora? Já que o tempo disponível e o resultado da anamnese não permitiriam a você fechar o edital, o MentorIA irá substituir os assuntos com menor incidência na prova e menor probabilidade de aparecerem pelos resumos, garantindo que você veja todo o edital, do seu jeito.
          </span>
          {on && preview.turboAulas > 0 && (
            <span className="block text-sm font-semibold text-gold">{preview.turboAulas} {preview.turboAulas === 1 ? "aula será estudada" : "aulas serão estudadas"} por resumo.</span>
          )}
        </span>
      </label>

      {on && (
        <div
          role="region"
          aria-label="Aviso sobre o Modo Turbo"
          className="rounded-2xl border border-amber-500/40 bg-amber-500/10 p-4 sm:p-5 text-sm space-y-2.5 transition-all animate-in fade-in slide-in-from-top-2"
        >
          <div className="flex items-center gap-2 font-display text-base font-bold uppercase text-amber-400">
            <AlertTriangle className="h-4 w-4 shrink-0 text-amber-400" aria-hidden />
            Atenção ao Modo Turbo
          </div>
          <p className={cx("text-sm leading-relaxed", on ? "text-on-ink" : "text-text")}>
            <strong>Atenção ao Modo Turbo:</strong> este modo prioriza a cobertura teórica de todo o edital, reduzindo o tempo disponível para revisões e resolução de questões. Se o sistema calculou que seu planejamento já cobre boa parte do conteúdo — mais de 80% —, o planejamento normal tende a ser mais adequado. Ele permite priorizar os assuntos de maior peso e incidência, reduzindo proporcionalmente o esforço dedicado às disciplinas e aos temas menos importantes, sem comprometer desnecessariamente a revisão e a prática por questões.
          </p>
        </div>
      )}
    </Card>
  );
}
