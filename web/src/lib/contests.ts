import type { Contest } from "@/generated/prisma/client";
import { COMBOS, comboMembers, isCombo, type ComboKey } from "./combos";

export interface ContestInfo {
  /** parte da URL: /lista-de-espera/<slug> */
  slug: string;
  key: Contest;
  org: "CBMPE" | "PCPE" | "PMPE";
  /** nome do cargo, sem a corporação */
  role: string;
  /** "Praça", "Oficial"… */
  category: string;
  /** imagem de fundo do card (em /public) */
  image: string;
  /** posição do recorte da imagem no card */
  imagePosition: string;
  /** false: o planejador ainda está em desenvolvimento; a pessoa entra na lista de espera pagando */
  available: boolean;
}

export const CONTESTS: ContestInfo[] = [
  { slug: "cbmpe-soldado", key: "CBMPE_SOLDADO", org: "CBMPE", role: "Soldado", category: "Praça", image: "/images/CBMPE.webp", imagePosition: "center 30%", available: true },
  { slug: "cbmpe-oficial", key: "CBMPE_OFICIAL", org: "CBMPE", role: "2º Tenente", category: "Oficial", image: "/images/CBMPE.webp", imagePosition: "center 70%", available: true },
  { slug: "cbmpe-cfoa", key: "CBMPE_CFOA", org: "CBMPE", role: "2º Tenente CFOA", category: "Quadro de Administração", image: "/images/CBMPE.webp", imagePosition: "center 70%", available: true },
  { slug: "pmpe-soldado", key: "PMPE_SOLDADO", org: "PMPE", role: "Soldado", category: "Praça", image: "/images/PMPE.webp", imagePosition: "center 30%", available: true },
  { slug: "pmpe-oficial", key: "PMPE_OFICIAL", org: "PMPE", role: "2º Tenente", category: "Oficial", image: "/images/PMPE.webp", imagePosition: "center 70%", available: true },
  { slug: "cbmpe-combo", key: "CBMPE_COMBO", org: "CBMPE", role: "2º Tenente + Soldado", category: "Combo", image: "/images/CBMPE.webp", imagePosition: "center 50%", available: true },
  { slug: "pmpe-combo", key: "PMPE_COMBO", org: "PMPE", role: "2º Tenente + Soldado", category: "Combo", image: "/images/PMPE.webp", imagePosition: "center 50%", available: true },
  { slug: "pcpe-agente", key: "PCPE_AGENTE", org: "PCPE", role: "Agente de Polícia", category: "", image: "/images/PCPE.webp", imagePosition: "center", available: true },
];

export const CONTEST_SUBTITLES: Record<Contest, string> = {
  CBMPE_OFICIAL: "OFICIAL - CBMPE",
  CBMPE_CFOA: "2º TENENTE CFOA - CBMPE",
  CBMPE_SOLDADO: "PRAÇA - CBMPE",
  PMPE_OFICIAL: "OFICIAL - PMPE",
  PMPE_SOLDADO: "PRAÇA - PMPE",
  PCPE_AGENTE: "AGENTE - PCPE",
  CBMPE_COMBO: "OFICIAL + PRAÇA - CBMPE",
  PMPE_COMBO: "OFICIAL + PRAÇA - PMPE",
};

export interface ContestPackage {
  name: string;
  url: string;
}

/** Pacote do Estratégia usado como referência para a divisão de páginas de cada concurso. */
export const CONTEST_PACKAGES: Partial<Record<Contest, ContestPackage>> = {
  CBMPE_SOLDADO: {
    name: "CBM-PE (Soldado) Pacote",
    url: "https://www.estrategiaconcursos.com.br/app/dashboard/pacote/384949",
  },
  CBMPE_OFICIAL: {
    name: "CBM-PE (Oficial) Pacote",
    url: "https://www.estrategiaconcursos.com.br/app/dashboard/pacote/384948",
  },
  PMPE_SOLDADO: {
    name: "PM-PE (Soldado) Pacote Completo",
    url: "https://www.estrategiaconcursos.com.br/app/dashboard/pacote/361832",
  },
  PMPE_OFICIAL: {
    name: "PM-PE (Oficial) Pacote",
    url: "https://www.estrategiaconcursos.com.br/app/dashboard/pacote/361831",
  },
  PCPE_AGENTE: {
    name: "PC-PE (Agente de Polícia) Pacote",
    url: "https://www.estrategiaconcursos.com.br/app/dashboard/pacote/361849",
  },
};

const BASE_CONTEST_SUBJECTS = {
  CBMPE_OFICIAL: [
    "lingua-portuguesa",
    "lingua-inglesa",
    "lingua-espanhola",
    "informatica",
    "matematica",
    "estatistica",
    "fisica",
    "quimica",
    "biologia",
    "direito-constitucional",
    "direito-administrativo",
    "direito-penal-militar",
    "legislacoes-pe",
  ],
  CBMPE_CFOA: [
    "direito-penal-militar",
    "direito-constitucional",
    "direito-administrativo",
    "direitos-humanos",
    "direito-processual-penal-militar",
    "administracao",
    "raciocinio-logico",
    "legislacoes-pe",
    "lingua-portuguesa",
  ],
  // Edital de 29/09/2026, Tabela 10.1 (sem Legislações de PE, que só o 2º Tenente cobra)
  CBMPE_SOLDADO: [
    "lingua-portuguesa",
    "informatica",
    "matematica",
    "raciocinio-logico",
    "fisica",
    "biologia",
    "direito-constitucional",
    "atualidades",
    "historia-pe",
  ],
  PMPE_SOLDADO: [
    "lingua-portuguesa",
    "historia-pe",
    "raciocinio-logico",
    "informatica",
    "direito-constitucional",
    "legislacoes-pe",
  ],
  PMPE_OFICIAL: [
    "lingua-portuguesa",
    "lingua-inglesa",
    "lingua-espanhola",
    "raciocinio-logico",
    "estatistica",
    "informatica",
    "direito-constitucional",
    "direito-administrativo",
    "direito-penal-militar",
    "legislacoes-pe",
  ],
  PCPE_AGENTE: [
    "lingua-portuguesa",
    "informatica",
    "raciocinio-logico",
    "matematica",
    "estatistica",
    "contabilidade-geral",
    "legislacao-pcpe",
    "direito-constitucional",
    "direito-administrativo",
    "direito-penal",
    "legislacao-penal-especial",
    "direito-processual-penal",
  ],
} satisfies Record<Exclude<Contest, ComboKey>, string[]>;

/** União das disciplinas dos dois concursos do combo (a ordem do Oficial primeiro, depois as exclusivas do Soldado). */
function unionSubjects(combo: ComboKey): string[] {
  const { oficial, praca } = COMBOS[combo];
  return [...new Set([...BASE_CONTEST_SUBJECTS[oficial], ...BASE_CONTEST_SUBJECTS[praca]])];
}

export const CONTEST_SUBJECTS: Record<Contest, string[]> = {
  ...BASE_CONTEST_SUBJECTS,
  CBMPE_COMBO: unionSubjects("CBMPE_COMBO"),
  PMPE_COMBO: unionSubjects("PMPE_COMBO"),
};

/** Disciplinas do edital do concurso (as duas línguas estrangeiras quando o edital dá a opção). */
export function contestSubjectIds(contest: Contest): string[] {
  return CONTEST_SUBJECTS[contest] ?? CONTEST_SUBJECTS.CBMPE_OFICIAL;
}

export function contestBySlug(slug: string): ContestInfo | undefined {
  return CONTESTS.find((c) => c.slug === slug);
}

export function contestTitle(c: ContestInfo): string {
  return `${c.org} · Cargo: ${c.role}${c.category ? ` (${c.category})` : ""}`;
}

/**
 * Um assunto do edital (EditalItem) vale para o concurso quando não é restrito a outros (`onlyContests`) nem o exclui
 * (`excludeContests`). Sem concurso informado, só valem os assuntos não restritos.
 */
export function editalItemApplies(
  item: { onlyContests?: readonly string[] | null; excludeContests?: readonly string[] | null },
  contest: string | null | undefined,
): boolean {
  if (isCombo(contest)) return comboMembers(contest).some((m) => editalItemApplies(item, m));
  const only = item.onlyContests ?? [];
  if (only.length) return !!contest && only.includes(contest);
  return !contest || !(item.excludeContests ?? []).includes(contest);
}

/** Pacote do material usado como referência de uma disciplina: no combo, o do membro cujo edital a tem (o Oficial primeiro). */
export function packageFor(contest: Contest | null | undefined, subjectId: string): ContestPackage | undefined {
  const c = contest ?? "CBMPE_OFICIAL";
  const member = comboMembers(c).find((m) => BASE_CONTEST_SUBJECTS[m as keyof typeof BASE_CONTEST_SUBJECTS]?.includes(subjectId)) ?? comboMembers(c)[0];
  return CONTEST_PACKAGES[member];
}
