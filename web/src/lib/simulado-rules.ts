import type { Contest } from "@/generated/prisma/client";

export interface ExamSubjectRule {
  subjectId: string;
  name: string;
  block: "I" | "II" | "III";
  count: number;
}

export type EssayStyle = "AOCP_DISSERTACAO" | "CEBRASPE_REDACAO";

export interface EssayCriterion {
  id: string;
  name: string;
  max: number;
}

export interface EssayRule {
  style: EssayStyle;
  maxScore: number;
  /** abaixo disto o candidato é eliminado */
  minScore: number;
  minLines: number;
  maxLines: number;
  criteria: EssayCriterion[];
}

/** Instituto AOCP, Tabela 12.2 dos editais de 29/09/2026 (CBMPE retificada em 14/10/2026). */
function aocpEssay(maxes: [number, number, number, number], minScore: number): EssayRule {
  const names: [string, string][] = [
    ["tema", "Atendimento e desenvolvimento do tema / informatividade e argumentação"],
    ["coesao", "Coesão e coerência"],
    ["estrutura", "Estrutura do texto dissertativo-argumentativo e dos parágrafos"],
    ["gramatica", "Modalidade gramatical"],
  ];
  return {
    style: "AOCP_DISSERTACAO",
    maxScore: maxes.reduce((a, b) => a + b, 0),
    minScore,
    minLines: 15,
    maxLines: 20,
    criteria: names.map(([id, name], i) => ({ id, name, max: maxes[i] })),
  };
}

const ESSAY_AOCP_PRACA = aocpEssay([10, 10, 10, 10], 12);
const ESSAY_AOCP_OFICIAL = aocpEssay([8, 8, 7, 7], 9);

/**
 * Cebraspe, itens 9.1 e 9.8.5 do edital PCPE 2026: nota de conteúdo (NC, até 30) menos 6 × erros ÷ linhas escritas.
 * O edital fixa só o teto da NC; a divisão entre apresentação e desenvolvimento é do MentorIA.
 */
const ESSAY_PCPE: EssayRule = {
  style: "CEBRASPE_REDACAO",
  maxScore: 30,
  minScore: 15,
  minLines: 1,
  maxLines: 30,
  criteria: [
    { id: "apresentacao", name: "Apresentação e estrutura textual", max: 6 },
    { id: "tema", name: "Desenvolvimento do tema", max: 24 },
  ],
};

export interface ContestExamConfig {
  contest: Contest;
  title: string;
  role: string;
  durationMinutes: number;
  durationSeconds: number;
  totalQuestions: number;
  minPercentPerBlock: number;
  minPercentTotal: number;
  noZeroInAnyArea: boolean;
  /** ausente = a prova não tem redação */
  essay?: EssayRule;
  blocks: {
    I: { name: string; totalQuestions: number; minQuestions: number };
    II: { name: string; totalQuestions: number; minQuestions: number };
    III?: { name: string; totalQuestions: number; minQuestions: number };
  };
  subjects: ExamSubjectRule[];
}

export type SupportedSimuladoContest =
  | "CBMPE_OFICIAL"
  | "CBMPE_CFOA"
  | "CBMPE_SOLDADO"
  | "PMPE_OFICIAL"
  | "PMPE_SOLDADO"
  | "PCPE_AGENTE";

/** Concursos cujo edital agrupa as disciplinas em blocos próprios (não usam os blocos I/II/III globais de Subject.block). */
export function usesOwnExamBlocks(contest?: Contest | string | null): boolean {
  return contest === "PCPE_AGENTE" || contest === "CBMPE_CFOA";
}

export const EXAM_CONFIGS: Record<SupportedSimuladoContest, ContestExamConfig> = {
  CBMPE_OFICIAL: {
    contest: "CBMPE_OFICIAL",
    title: "CBMPE — 2º Tenente (Oficial BM)",
    role: "Oficial CFO",
    durationMinutes: 300, // 5h (objetiva + redação)
    durationSeconds: 300 * 60,
    totalQuestions: 70,
    minPercentPerBlock: 30,
    minPercentTotal: 30,
    noZeroInAnyArea: true,
    essay: ESSAY_AOCP_OFICIAL,
    blocks: {
      I: { name: "Bloco I", totalQuestions: 20, minQuestions: 6 },
      II: { name: "Bloco II", totalQuestions: 20, minQuestions: 6 },
      III: { name: "Bloco III", totalQuestions: 30, minQuestions: 9 },
    },
    subjects: [
      // Bloco I (20 questões)
      { subjectId: "lingua-portuguesa", name: "Língua Portuguesa", block: "I", count: 5 },
      { subjectId: "FOREIGN_LANG", name: "Língua Estrangeira (Inglês ou Espanhol)", block: "I", count: 5 },
      { subjectId: "informatica", name: "Informática", block: "I", count: 5 },
      { subjectId: "estatistica", name: "Estatística", block: "I", count: 5 },
      // Bloco II (20 questões)
      { subjectId: "matematica", name: "Matemática", block: "II", count: 5 },
      { subjectId: "fisica", name: "Física", block: "II", count: 5 },
      { subjectId: "quimica", name: "Química", block: "II", count: 5 },
      { subjectId: "biologia", name: "Biologia", block: "II", count: 5 },
      // Bloco III (30 questões)
      { subjectId: "direito-constitucional", name: "Direito Constitucional", block: "III", count: 8 },
      { subjectId: "direito-administrativo", name: "Direito Administrativo", block: "III", count: 7 },
      { subjectId: "direito-penal-militar", name: "Direito Penal Militar", block: "III", count: 5 },
      { subjectId: "legislacoes-pe", name: "Legislações Pertinentes aos Militares de PE", block: "III", count: 10 },
    ],
  },
  CBMPE_CFOA: {
    contest: "CBMPE_CFOA",
    title: "CBMPE — 2º Tenente CFOA (Oficiais da Administração)",
    role: "Oficial CFOA",
    durationMinutes: 300, // 5h (objetiva)
    durationSeconds: 300 * 60,
    totalQuestions: 100,
    minPercentPerBlock: 0,
    minPercentTotal: 50, // mínimo de 50 pontos no total
    noZeroInAnyArea: true, // zerar qualquer disciplina reprova
    blocks: {
      I: { name: "Bloco I (Direito)", totalQuestions: 50, minQuestions: 0 },
      II: { name: "Bloco II (Conhecimentos Gerais)", totalQuestions: 50, minQuestions: 0 },
    },
    subjects: [
      // Bloco I – Direito (50 questões)
      { subjectId: "direito-penal-militar", name: "Direito Penal Militar", block: "I", count: 10 },
      { subjectId: "direito-constitucional", name: "Direito Constitucional", block: "I", count: 10 },
      { subjectId: "direito-administrativo", name: "Direito Administrativo", block: "I", count: 15 },
      { subjectId: "direitos-humanos", name: "Direitos Humanos", block: "I", count: 5 },
      { subjectId: "direito-processual-penal-militar", name: "Direito Processual Penal Militar", block: "I", count: 10 },
      // Bloco II – Conhecimentos Gerais (50 questões)
      { subjectId: "administracao", name: "Noções de Administração", block: "II", count: 10 },
      { subjectId: "raciocinio-logico", name: "Raciocínio Lógico", block: "II", count: 5 },
      { subjectId: "legislacoes-pe", name: "Legislação Extravagante", block: "II", count: 15 },
      { subjectId: "lingua-portuguesa", name: "Língua Portuguesa", block: "II", count: 20 },
    ],
  },
  CBMPE_SOLDADO: {
    contest: "CBMPE_SOLDADO",
    title: "CBMPE — Soldado do Corpo de Bombeiros Militar",
    role: "Soldado CFSd",
    durationMinutes: 300, // 5h (objetiva + redação)
    durationSeconds: 300 * 60,
    totalQuestions: 60,
    minPercentPerBlock: 30,
    minPercentTotal: 30,
    noZeroInAnyArea: true,
    // Edital de 29/09/2026 (DOE-PE), Tabela 10.1 — 201 Soldado do Corpo de Bombeiros Militar
    essay: ESSAY_AOCP_PRACA,
    blocks: {
      I: { name: "Bloco I", totalQuestions: 30, minQuestions: 9 },
      II: { name: "Bloco II", totalQuestions: 10, minQuestions: 3 },
      III: { name: "Bloco III", totalQuestions: 20, minQuestions: 6 },
    },
    subjects: [
      // Bloco I (30 questões)
      { subjectId: "lingua-portuguesa", name: "Língua Portuguesa", block: "I", count: 10 },
      { subjectId: "informatica", name: "Informática", block: "I", count: 5 },
      { subjectId: "matematica", name: "Matemática", block: "I", count: 10 },
      { subjectId: "raciocinio-logico", name: "Raciocínio Lógico", block: "I", count: 5 },
      // Bloco II (10 questões)
      { subjectId: "fisica", name: "Física", block: "II", count: 5 },
      { subjectId: "biologia", name: "Biologia", block: "II", count: 5 },
      // Bloco III (20 questões)
      { subjectId: "direito-constitucional", name: "Direito Constitucional", block: "III", count: 10 },
      { subjectId: "atualidades", name: "Atualidades", block: "III", count: 5 },
      { subjectId: "historia-pe", name: "História de Pernambuco", block: "III", count: 5 },
    ],
  },
  PMPE_SOLDADO: {
    contest: "PMPE_SOLDADO",
    title: "PMPE — Soldado da Polícia Militar (QPMG)",
    role: "Soldado CFSd",
    durationMinutes: 300, // 5h (objetiva + redação)
    durationSeconds: 300 * 60,
    totalQuestions: 60,
    minPercentPerBlock: 30,
    minPercentTotal: 30,
    noZeroInAnyArea: true,
    essay: ESSAY_AOCP_PRACA,
    blocks: {
      I: { name: "Bloco I", totalQuestions: 20, minQuestions: 6 },
      II: { name: "Bloco II", totalQuestions: 20, minQuestions: 6 },
      III: { name: "Bloco III", totalQuestions: 20, minQuestions: 6 },
    },
    subjects: [
      // Bloco I (20 questões)
      { subjectId: "lingua-portuguesa", name: "Língua Portuguesa", block: "I", count: 10 },
      { subjectId: "historia-pe", name: "História de Pernambuco", block: "I", count: 10 },
      // Bloco II (20 questões)
      { subjectId: "raciocinio-logico", name: "Raciocínio Lógico", block: "II", count: 10 },
      { subjectId: "informatica", name: "Informática", block: "II", count: 10 },
      // Bloco III (20 questões)
      { subjectId: "direito-constitucional", name: "Direito Constitucional", block: "III", count: 10 },
      { subjectId: "legislacoes-pe", name: "Direitos Humanos e Legislação Extravagante", block: "III", count: 10 },
    ],
  },
  PMPE_OFICIAL: {
    contest: "PMPE_OFICIAL",
    title: "PMPE — 2º Tenente da Polícia Militar (QOPM)",
    role: "Oficial CFO",
    durationMinutes: 300, // 5h (objetiva + redação)
    durationSeconds: 300 * 60,
    totalQuestions: 70,
    minPercentPerBlock: 30,
    minPercentTotal: 30,
    noZeroInAnyArea: true,
    essay: ESSAY_AOCP_OFICIAL,
    blocks: {
      I: { name: "Bloco I", totalQuestions: 30, minQuestions: 9 },
      II: { name: "Bloco II", totalQuestions: 20, minQuestions: 6 },
      III: { name: "Bloco III", totalQuestions: 20, minQuestions: 6 },
    },
    subjects: [
      // Bloco I (30 questões)
      { subjectId: "lingua-portuguesa", name: "Língua Portuguesa", block: "I", count: 10 },
      { subjectId: "FOREIGN_LANG", name: "Língua Estrangeira (Inglês ou Espanhol)", block: "I", count: 5 },
      { subjectId: "raciocinio-logico", name: "Raciocínio Lógico", block: "I", count: 5 },
      { subjectId: "estatistica", name: "Estatística", block: "I", count: 5 },
      { subjectId: "informatica", name: "Informática", block: "I", count: 5 },
      // Bloco II (20 questões)
      { subjectId: "direito-constitucional", name: "Direito Constitucional", block: "II", count: 5 },
      { subjectId: "direito-administrativo", name: "Direito Administrativo", block: "II", count: 5 },
      { subjectId: "direito-penal", name: "Direito Penal", block: "II", count: 5 },
      { subjectId: "direito-processual-penal", name: "Direito Processual Penal", block: "II", count: 5 },
      // Bloco III (20 questões)
      { subjectId: "legislacoes-pe", name: "Direitos e Garantias Fundamentais", block: "III", count: 10 },
      { subjectId: "direito-penal-militar", name: "Direito Penal Militar", block: "III", count: 5 },
      { subjectId: "direito-processual-penal-militar", name: "Direito Processual Penal Militar", block: "III", count: 5 },
    ],
  },
  PCPE_AGENTE: {
    contest: "PCPE_AGENTE",
    title: "PCPE — Agente de Polícia",
    role: "Agente de Polícia",
    durationMinutes: 240, // 4h (objetiva + redação)
    durationSeconds: 240 * 60,
    totalQuestions: 60,
    minPercentPerBlock: 0,
    minPercentTotal: 50, // mínimo de 30 pontos no total (50%)
    noZeroInAnyArea: false,
    essay: ESSAY_PCPE,
    blocks: {
      I: { name: "Prova Objetiva P1 (Noções de Direito)", totalQuestions: 20, minQuestions: 0 },
      II: { name: "Prova Objetiva P2 (Conhecimentos Específicos)", totalQuestions: 40, minQuestions: 0 },
    },
    subjects: [
      // Bloco I - Noções de Direito (20 questões)
      { subjectId: "legislacao-pcpe", name: "Legislação Estadual da PCPE", block: "I", count: 4 },
      { subjectId: "direito-constitucional", name: "Direito Constitucional", block: "I", count: 4 },
      { subjectId: "direito-administrativo", name: "Direito Administrativo", block: "I", count: 4 },
      { subjectId: "direito-penal", name: "Direito Penal", block: "I", count: 3 },
      { subjectId: "legislacao-penal-especial", name: "Legislação Penal Especial (Direito Penal)", block: "I", count: 2 },
      { subjectId: "direito-processual-penal", name: "Direito Processual Penal", block: "I", count: 3 },
      // Bloco II - Conhecimentos Específicos (40 questões)
      { subjectId: "lingua-portuguesa", name: "Língua Portuguesa", block: "II", count: 10 },
      { subjectId: "informatica", name: "Noções de Informática", block: "II", count: 10 },
      { subjectId: "contabilidade-geral", name: "Contabilidade Geral", block: "II", count: 10 },
      { subjectId: "raciocinio-logico", name: "Raciocínio Lógico", block: "II", count: 3 },
      { subjectId: "matematica", name: "Matemática", block: "II", count: 3 },
      { subjectId: "estatistica", name: "Noções de Estatística", block: "II", count: 4 },
    ],
  },
};
