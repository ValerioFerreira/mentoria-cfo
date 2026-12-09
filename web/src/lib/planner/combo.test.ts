import { describe, expect, it } from "vitest";
import { comboInput } from "../../../scripts/combo-demo";
import { COMBOS, type ComboKey } from "../combos";
import { generatePlan } from "./index";
import { aulaAppliesTo, aulaShares } from "./select";
import { loadCatalog, loadImportance, loadSegments } from "./fixtures";
import { planFromResult, verifyPlan } from "./verify";

const catalog = loadCatalog();
const segments = loadSegments();
type Plan = ReturnType<typeof generatePlan>;
const cov = (p: Plan, contest: string) => p.coverage.contests!.find((c) => c.contest === contest)!;
const minutesBy = (p: Plan, subject: string) => p.weeks.flatMap((w) => w.activities).filter((a) => a.subjectId === subject).reduce((n, a) => n + a.minutes, 0);

describe("planos combo", () => {
  for (const combo of Object.keys(COMBOS) as ComboKey[]) {
    const { oficial, praca } = COMBOS[combo];

    it(`${combo}: a prioridade desloca a cobertura para o concurso escolhido`, () => {
      const a = generatePlan(comboInput(combo, oficial, 15, 0, false).input);
      const b = generatePlan(comboInput(combo, praca, 15, 0, false).input);
      expect(cov(a, oficial).selected).toBeGreaterThan(cov(b, oficial).selected);
      expect(cov(b, praca).selected).toBeGreaterThan(cov(a, praca).selected);
    });

    it(`${combo}: o concurso secundário não perde suas disciplinas exclusivas, mesmo com pouco tempo`, () => {
      for (const priority of [oficial, praca]) {
        const p = generatePlan(comboInput(combo, priority, 15, 0, false).input);
        const other = priority === oficial ? praca : oficial;
        for (const s of cov(p, other).subjects) expect(s.coverage, `${s.subjectId} (${other})`).toBeGreaterThan(0);
      }
    });

    it(`${combo}: passa na verificação de planos (15/25/40 h, com e sem Turbo)`, () => {
      for (const hours of [15, 25, 40]) {
        for (const turbo of [false, true]) {
          for (const priority of [oficial, praca]) {
            const { input, importance } = comboInput(combo, priority, hours, 0, turbo);
            const plan = generatePlan(input);
            const rep = verifyPlan({ ...planFromResult(plan, input.startDate, input.examDate), contest: combo }, { catalog, segments, importance });
            expect(rep.errors, `${combo} ${hours}h turbo=${turbo} prio=${priority}`).toEqual([]);
            expect(plan.params.request.combo).toEqual({ contests: [oficial, praca], priority });
          }
        }
      }
    });

    it(`${combo}: cada aula aparece uma vez só e a Teoria segue a ordem do curso`, () => {
      const p = generatePlan(comboInput(combo, oficial, 40, 0, false).input);
      const teorias = p.weeks.flatMap((w) => w.activities).filter((a) => a.type === "TEORIA");
      const keys = teorias.map((a) => a.key);
      expect(new Set(keys).size).toBe(keys.length);
      for (const subject of new Set(teorias.map((a) => a.subjectId))) {
        const numberOf = new Map(catalog.subjects.flatMap((s) => s.aulas.map((a) => [a.id, a.number] as const)));
        const nums = teorias.filter((a) => a.subjectId === subject).map((a) => numberOf.get(a.aulaId)!);
        expect(nums, subject).toEqual([...nums].sort((x, y) => x - y));
      }
    });

    it(`${combo}: invariante dos dados — numa disciplina comum, o edital de cada concurso é decidido por aula`, () => {
      // o motor reparte as questões de cada prova pelas aulas que valem para ela (aulaAppliesTo, filtros do catálogo); isso é
      // exato se, numa disciplina que as duas provas cobram, cada aula aparece inteira ou não aparece em cada concurso
      const members = comboInput(combo, oficial, 15, 0, false).input.combo!.members;
      for (const m of members) {
        const imp = loadImportance(m.contest);
        for (const s of catalog.subjects) {
          if (!members.every((x) => (x.examQuestions[s.id] ?? 0) > 0)) continue;
          for (const a of s.aulas.filter((x) => x.selectable && (segments[x.id] ?? []).length)) {
            const seen = (segments[a.id] ?? []).map((sg) => imp[sg.id] !== null && imp[sg.id] !== undefined);
            expect(new Set(seen).size, `${a.id} (${m.contest})`).toBe(1);
            expect(seen[0], `${a.id} (${m.contest})`).toBe(aulaAppliesTo(a, m.contest));
          }
        }
      }
    });
  }

  it("prioridade no Soldado dá à Matemática (10 no Soldado, 5 no Oficial) ao menos o mesmo tempo", () => {
    const oficial = generatePlan(comboInput("CBMPE_COMBO", "CBMPE_OFICIAL", 15, 0, false).input);
    const praca = generatePlan(comboInput("CBMPE_COMBO", "CBMPE_SOLDADO", 15, 0, false).input);
    expect(minutesBy(praca, "matematica")).toBeGreaterThanOrEqual(minutesBy(oficial, "matematica"));
  });

  it("CBMPE_COMBO: as disciplinas seguem as tabelas 10.1 e 10.2 do edital", () => {
    const [of, sd] = comboInput("CBMPE_COMBO", "CBMPE_OFICIAL", 15, 0, false).input.combo!.members;
    const both = Object.keys(of.examQuestions).filter((s) => (sd.examQuestions[s] ?? 0) > 0).sort();
    expect(both).toEqual(["biologia", "direito-constitucional", "fisica", "informatica", "lingua-portuguesa", "matematica"]);
    expect(sd.examQuestions["legislacoes-pe"] ?? 0).toBe(0);
    expect(Object.keys(sd.examQuestions).filter((s) => !(of.examQuestions[s] > 0)).sort()).toEqual(["atualidades", "historia-pe", "raciocinio-logico"]);
  });

  it("combo: cada prova reparte as questões só pelas aulas do próprio edital (Direito Constitucional do Soldado é menor)", () => {
    const dc = catalog.subjects.find((s) => s.id === "direito-constitucional")!;
    const aulas = dc.aulas.filter((a) => a.selectable && (aulaAppliesTo(a, "CBMPE_OFICIAL") || aulaAppliesTo(a, "CBMPE_SOLDADO")));
    const weights = [
      { contest: "CBMPE_OFICIAL", weight: 0.5, examQuestions: { "direito-constitucional": 8 } },
      { contest: "CBMPE_SOLDADO", weight: 1, examQuestions: { "direito-constitucional": 10 } },
    ];
    const shares = aulaShares(aulas, "direito-constitucional", weights);
    const sum = [...shares.values()].reduce((n, x) => n + x, 0);
    expect(sum).toBeCloseTo(1, 9);
    const inc = (c: string) => aulas.filter((a) => aulaAppliesTo(a, c)).reduce((n, a) => n + a.incidence, 0);
    const controle = aulas.find((a) => a.id === "direito-constitucional/a17")!; // controle de constitucionalidade: só no 2º Tenente
    const principios = aulas.find((a) => a.id === "direito-constitucional/c06")!; // princípios fundamentais: só nos Soldados
    expect(aulaAppliesTo(controle, "CBMPE_SOLDADO")).toBe(false);
    expect(aulaAppliesTo(principios, "CBMPE_OFICIAL")).toBe(false);
    expect(shares.get(controle.id)).toBeCloseTo((4 * controle.incidence) / inc("CBMPE_OFICIAL") / 14, 9);
    expect(shares.get(principios.id)).toBeCloseTo((10 * principios.incidence) / inc("CBMPE_SOLDADO") / 14, 9);
    // num concurso só (ou com os mesmos editais), vale a incidência sobre o total
    const plain = aulaShares(aulas, "direito-constitucional");
    const total = aulas.reduce((n, a) => n + a.incidence, 0);
    expect(plain.get(controle.id)).toBeCloseTo(controle.incidence / total, 12);
  });

  it("combo com prioridade inválida é recusado", () => {
    const { input } = comboInput("CBMPE_COMBO", "CBMPE_OFICIAL", 25, 0, false);
    expect(() => generatePlan({ ...input, combo: { ...input.combo, priority: "PMPE_OFICIAL" } })).toThrow(/prioridade/i);
  });
});
