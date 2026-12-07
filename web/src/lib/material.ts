import "server-only";
import { readFileSync } from "node:fs";
import path from "node:path";
import { cookies } from "next/headers";
import type { MaterialChapter, MaterialChoice } from "@/lib/directive";

/**
 * Material próprio MentorIA: páginas de cada capítulo nos PDFs, lidas do índice gerado por pipeline/build_material.py
 * (content/material/index.json, espelhado em web/content/material/index.json). Cada trecho do edital é um capítulo.
 */
interface IndexChapter {
  numero: number;
  titulo: string;
  pagina: number | null;
  ate: number | null;
  mapa: number | null;
  revisao: number | null;
  questoes: { pagina: number; ate: number } | null;
}
interface IndexVolume {
  titulo: string;
  numero: number;
  disciplina: string;
  paginas: number;
  atualizadoEm?: string | null;
  capitulos: Record<string, IndexChapter>;
}

let cache: Map<string, MaterialChapter> | null = null;
const volumeMeta = new Map<string, { paginas: number; titulo: string }>();

/**
 * Acervo de seções (26/11/2026): PDFs por grande tema, montados por concurso (content/acervo/_pdfs-index.json, gerado por
 * pipeline/build_material.py --concurso). Cada seção é um "capítulo" com unit = "seção"; o id do PDF no site é
 * "acervo/<disciplina>/<tema>" (rota /material/acervo/<disciplina>/<tema>). Só vale com MATERIAL_ACERVO=on, para a
 * produção não apontar para PDFs que ainda não estão no armazenamento.
 */
interface AcervoPdf {
  titulo: string;
  disciplina: string;
  paginas: number;
  concursos: string[];
  secoes: Record<string, IndexChapter>;
  trechos: Record<string, string[]>;
}
const acervoChapters = new Map<string, MaterialChapter>(); // id do PDF + seção -> capítulo
const acervoByContest = new Map<string, { pdfId: string; pdf: AcervoPdf }[]>();
let acervoLoaded = false;

export const acervoEnabled = () => process.env.MATERIAL_ACERVO === "on";

/**
 * Concursos que já recebem os PDFs do acervo (lançamento por concurso). Os demais seguem com os volumes, mesmo que o
 * índice traga PDFs para eles (o CFOA e o PCPE ainda têm PDFs não montados). MATERIAL_ACERVO_CONCURSOS sobrepõe a lista.
 */
export const ACERVO_CONTESTS_DEFAULT = ["CBMPE_OFICIAL", "CBMPE_COMBO"];
export function acervoContests(): string[] {
  const env = process.env.MATERIAL_ACERVO_CONCURSOS?.trim();
  return env ? env.split(",").map((s) => s.trim()).filter(Boolean) : ACERVO_CONTESTS_DEFAULT;
}

function loadAcervo() {
  if (acervoLoaded) return;
  acervoLoaded = true;
  if (!acervoEnabled()) return;
  try {
    const raw = JSON.parse(readFileSync(path.join(process.cwd(), "content", "acervo", "_pdfs-index.json"), "utf8")) as {
      pdfs: Record<string, AcervoPdf>;
      concursos: Record<string, string[]>;
    };
    for (const [id, p] of Object.entries(raw.pdfs)) {
      const pdfId = `acervo/${id}`;
      volumeMeta.set(pdfId, { paginas: p.paginas, titulo: p.titulo });
      for (const [sid, c] of Object.entries(p.secoes)) {
        if (!c.pagina || !c.ate) continue;
        acervoChapters.set(`${pdfId}|${sid}`, {
          trecho: sid, volumeId: pdfId, volumeNumber: 0, volumeTitle: p.titulo, subjectName: p.disciplina, chapter: c.numero,
          title: c.titulo, start: c.pagina, end: c.ate, mapPage: c.mapa, reviewPage: c.revisao, questions: c.questoes,
          unit: "seção", label: p.titulo,
        });
      }
    }
    const liberados = new Set(acervoContests());
    for (const [k, ids] of Object.entries(raw.concursos)) {
      if (!liberados.has(k)) continue;
      acervoByContest.set(k, ids.filter((id) => raw.pdfs[id]).map((id) => ({ pdfId: `acervo/${id}`, pdf: raw.pdfs[id] })));
    }
  } catch {
    // sem índice do acervo: vale o material por volume
  }
}

/** Seções do acervo (nos PDFs do concurso) que cobrem um trecho do planejador. */
function acervoFor(segmentId: string, contest: string | null | undefined): MaterialChapter[] {
  loadAcervo();
  if (!contest) return [];
  const out: MaterialChapter[] = [];
  for (const { pdfId, pdf } of acervoByContest.get(contest) ?? []) {
    for (const sid of pdf.trechos[segmentId] ?? []) {
      const c = acervoChapters.get(`${pdfId}|${sid}`);
      if (c && !out.some((x) => x.volumeId === c.volumeId && x.trecho === c.trecho)) out.push(c);
    }
  }
  return out.sort((x, y) => x.volumeId.localeCompare(y.volumeId) || x.chapter - y.chapter);
}

/**
 * Material próprio dos trechos de uma atividade, no concurso do plano: as seções do acervo, se todos os trechos têm seção
 * num PDF do concurso; senão, os capítulos dos volumes. `all` = todos os trechos têm material próprio.
 */
export function materialForSegments(segIds: string[], contest: string | null | undefined): { chapters: MaterialChapter[]; all: boolean } {
  const fromAcervo = segIds.map((id) => acervoFor(id, contest));
  if (segIds.length && fromAcervo.every((l) => l.length)) {
    const seen = new Set<string>();
    const chapters = fromAcervo.flat().filter((c) => !seen.has(c.volumeId + c.trecho) && seen.add(c.volumeId + c.trecho));
    return { chapters, all: true };
  }
  const chapters = segIds.map((id) => chapterFor(id)).filter((c): c is MaterialChapter => Boolean(c));
  return { chapters, all: segIds.length > 0 && chapters.length === segIds.length };
}

/** Material da Fixação de uma aula no concurso do plano (seções do acervo; sem elas, os capítulos do volume). */
export function materialForAula(aulaId: string, aulaSegIds: string[], contest: string | null | undefined): MaterialChapter[] {
  const seen = new Set<string>();
  const acervo = aulaSegIds.flatMap((id) => acervoFor(id, contest)).filter((c) => !seen.has(c.volumeId + c.trecho) && seen.add(c.volumeId + c.trecho));
  return acervo.length ? acervo : chaptersForAula(aulaId);
}

/** PDF do acervo disponível para o concurso (rota /material/acervo/...). Administrador: qualquer PDF conhecido. */
export function acervoPdfAllowed(pdfId: string, contest: string | null | undefined, anyContest = false): boolean {
  loadAcervo();
  if (!volumeMeta.has(pdfId)) return false;
  if (anyContest) return true;
  return Boolean(contest && (acervoByContest.get(contest) ?? []).some((p) => p.pdfId === pdfId));
}

function load(): Map<string, MaterialChapter> {
  if (cache) return cache;
  loadAcervo();
  const map = new Map<string, MaterialChapter>();
  try {
    const raw = JSON.parse(readFileSync(path.join(process.cwd(), "content", "material", "index.json"), "utf8")) as {
      volumes: Record<string, IndexVolume>;
    };
    for (const [volumeId, v] of Object.entries(raw.volumes)) {
      volumeMeta.set(volumeId, { paginas: v.paginas, titulo: v.titulo });
      for (const [trecho, c] of Object.entries(v.capitulos)) {
        if (!c.pagina || !c.ate) continue;
        map.set(trecho, {
          trecho, volumeId, volumeNumber: v.numero, volumeTitle: v.titulo, subjectName: v.disciplina, chapter: c.numero, title: c.titulo,
          start: c.pagina, end: c.ate, mapPage: c.mapa, reviewPage: c.revisao, questions: c.questoes, unit: "capítulo",
        });
      }
    }
  } catch {
    // sem índice (material ainda não gerado): as diretrizes ficam só no material-base
  }
  cache = map;
  return map;
}

/** Capítulo do material próprio que corresponde ao trecho (ou undefined, se o trecho ainda não tem capítulo publicado). */
export function chapterFor(segmentId: string): MaterialChapter | undefined {
  return load().get(segmentId);
}

/** Capítulos de todos os trechos de uma aula (a Fixação é por aula). */
export function chaptersForAula(aulaId: string): MaterialChapter[] {
  return [...load().values()].filter((c) => c.trecho.startsWith(aulaId + "/"));
}

/** Volumes conhecidos (para validar o caminho da rota do PDF). */
export function hasVolume(volumeId: string): boolean {
  for (const c of load().values()) if (c.volumeId === volumeId) return true;
  return false;
}

/** Capítulos de um volume (ou seções de um PDF do acervo), para achar o trecho de uma página. */
export function chaptersOfVolume(volumeId: string): MaterialChapter[] {
  load();
  if (volumeId.startsWith("acervo/")) return [...acervoChapters.values()].filter((c) => c.volumeId === volumeId);
  return [...load().values()].filter((c) => c.volumeId === volumeId);
}

/** Total de páginas e título de um volume do material próprio (ou null se o volume não existir). */
export function volumeInfo(volumeId: string): { paginas: number; titulo: string } | null {
  load();
  return volumeMeta.get(volumeId) ?? null;
}

export const MATERIAL_COOKIE = "material";

/** Material preferido do aluno (cookie; padrão: o material próprio MentorIA). */
export async function getMaterialChoice(): Promise<MaterialChoice> {
  const v = (await cookies()).get(MATERIAL_COOKIE)?.value;
  return v === "base" ? "base" : "mentoria";
}
