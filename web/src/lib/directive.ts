// Diretrizes: texto que diz ao aluno exatamente ONDE estudar (aula, página, tópico). Funções puras.

export interface SegmentRef {
  id: string;
  startPage: number;
  endPage: number;
  startPrinted: number | null;
  endPrinted: number | null;
  startTopic: string | null;
  startsMidTopic: boolean;
  stopBeforeTopic: string | null;
  endsMidTopic: boolean;
  endTopic: string | null;
  endsTheory: boolean;
  /** primeira linha da página inicial, quando não há cabeçalho algum antes dela (a diretriz cita o que a página abre dizendo) */
  startOpening?: string | null;
}

/** Âncoras de content/directive/anchors.json (pipeline/directive_anchors.py): o texto real impresso nas páginas. */
export interface SegmentAnchor {
  start: { kind: "heading" | "inside" | "opens"; text: string | null };
  stop: { kind: "heading" | "inside"; text: string | null } | null;
  startPage: number;
  endPage: number;
  startPrinted: number;
  endPrinted: number;
}

/** A diretriz do material-base usa SEMPRE as páginas e os textos das âncoras (conferidos contra o texto das páginas). */
export function withAnchor<T extends SegmentRef>(seg: T, a: SegmentAnchor | undefined): T {
  // trecho sem âncora (já não existe no conteúdo atual): sem texto de tópico que não possa ser conferido
  if (!a) return { ...seg, startTopic: null, startsMidTopic: false, startOpening: null, stopBeforeTopic: null, endsMidTopic: false, endTopic: null };
  const out: T = {
    ...seg,
    startPage: a.startPage, endPage: a.endPage, startPrinted: a.startPrinted, endPrinted: a.endPrinted,
    startTopic: a.start.kind === "opens" ? null : a.start.text,
    startsMidTopic: a.start.kind === "inside",
    startOpening: a.start.kind === "opens" ? a.start.text : null,
    stopBeforeTopic: null, endsMidTopic: false, endTopic: null,
  };
  if (a.stop?.kind === "heading") out.stopBeforeTopic = a.stop.text;
  else if (a.stop?.kind === "inside") { out.endsMidTopic = true; out.endTopic = a.stop.text; }
  return out;
}

export interface AulaRef {
  id: string;
  number: number;
  shortTitle: string;
  subjectName: string;
  printedOffset: number;
  /** material complementar do MentorIA (PDF próprio) em vez de aula do material-base */
  authored?: boolean;
  materialPath?: string | null;
}

/** Numeração dos complementos do MentorIA: 101, 102… aparecem como "Complemento 01", "Complemento 02"… */
export const COMPLEMENT_BASE = 100;

export interface FixRange {
  start: number;
  end: number;
  sourceAula?: string;
}

const q = (s: string) => `“${s.trim()}”`;

/** "pág. 12" ou "pág. 12 (impressa 11)" */
export function pageLabel(pdf: number, printed: number | null | undefined): string {
  return printed != null && printed !== pdf ? `pág. ${pdf} (impressa ${printed})` : `pág. ${pdf}`;
}

/** Formata a localização de página ou intervalo: "na pág. 5" ou "da pág. 5 à pág. 62" */
export function pageRangeLocation(
  firstPdf: number,
  firstPrinted: number | null | undefined,
  lastPdf: number,
  lastPrinted: number | null | undefined,
): string {
  if (firstPdf === lastPdf) {
    return `na ${pageLabel(firstPdf, firstPrinted)}`;
  }
  return `da ${pageLabel(firstPdf, firstPrinted)} à ${pageLabel(lastPdf, lastPrinted)}`;
}

export function aulaLabel(a: Pick<AulaRef, "number" | "shortTitle">): string {
  if (a.number > COMPLEMENT_BASE) return `Complemento ${String(a.number - COMPLEMENT_BASE).padStart(2, "0")} — ${a.shortTitle}`;
  return `Aula ${String(a.number).padStart(2, "0")} — ${a.shortTitle}`;
}

/** Uma frase por segmento de teoria. */
export function teoriaStep(seg: SegmentRef, authored = false): string {
  const start = seg.startsMidTopic
    ? `Continue na ${pageLabel(seg.startPage, seg.startPrinted)}${seg.startTopic ? `, dentro do tópico ${q(seg.startTopic)}` : ""}`
    : `Comece na ${pageLabel(seg.startPage, seg.startPrinted)}${seg.startTopic ? `, no tópico ${q(seg.startTopic)}` : seg.startOpening ? `, que abre com ${q(seg.startOpening)}` : ""}`;
  let end: string;
  // o título seguinte costuma abrir no meio da página: o que vem antes dele na pág. seguinte ainda é deste assunto
  if (seg.stopBeforeTopic) end = `estude até a ${pageLabel(seg.endPage, seg.endPrinted)}, parando antes do tópico ${q(seg.stopBeforeTopic)} (se ele começar no meio da pág. ${seg.endPage + 1}, leia também a parte da pág. ${seg.endPage + 1} que vem antes do título)`;
  else if (seg.endsTheory && authored) end = `estude até a ${pageLabel(seg.endPage, seg.endPrinted)}, a última do material`;
  else if (seg.endsTheory) end = `estude até a ${pageLabel(seg.endPage, seg.endPrinted)}, que encerra a teoria desta aula (o que vem depois são resumos e questões)`;
  else if (seg.endsMidTopic) end = `estude até o fim da ${pageLabel(seg.endPage, seg.endPrinted)}${seg.endTopic ? ` (você ainda estará dentro de ${q(seg.endTopic)}; a próxima atividade continua dali)` : ""}`;
  else end = `estude até a ${pageLabel(seg.endPage, seg.endPrinted)}`;
  return `${start}, e ${end}.`;
}

export interface TeoriaDirective {
  heading: string;
  steps: string[];
  pages: number;
}

export function teoriaDirective(aula: AulaRef, segs: SegmentRef[]): TeoriaDirective {
  const ordered = [...segs].sort((a, b) => a.startPage - b.startPage);
  return {
    heading: `${aula.subjectName} · ${aulaLabel(aula)}`,
    steps: ordered.map((seg) => teoriaStep(seg, aula.authored)),
    pages: ordered.reduce((n, s) => n + (s.endPage - s.startPage + 1), 0),
  };
}

/** Modo Turbo: o resumo analítico substitui a leitura do material; as páginas ficam indicadas só para consulta. */
export function turboDirective(aula: AulaRef, segs: SegmentRef[], minutes?: number): TeoriaDirective {
  const ordered = [...segs].sort((a, b) => a.startPage - b.startPage);
  const first = ordered[0];
  const last = ordered[ordered.length - 1];
  const steps = [
    `Modo Turbo: o tempo disponível pede foco, então ${ordered.length > 1 ? "estes assuntos serão estudados" : "este assunto será estudado"} pelo resumo analítico${minutes ? ` (≈ ${minutes} min de leitura)` : ""}. Leia-o com atenção, sem pular partes.`,
    "Depois, leia o Bizu logo abaixo (resumo sintético e itens de Certo/Errado) para fixar os pontos que mais caem.",
    "Escreva no campo “Meu resumo” o que você lembra, com as suas palavras: é o que você vai reler na Revisão.",
  ];
  if (first && last && !aula.authored) {
    steps.push(`Se um ponto ficar confuso, a teoria completa está ${pageRangeLocation(first.startPage, first.startPrinted, last.endPage, last.endPrinted)} (${aulaLabel(aula)}).`);
  }
  return { heading: `${aula.subjectName} · ${aulaLabel(aula)}`, steps, pages: 0 };
}

export function revisaoSteps(): string[] {
  return [
    "Sem consultar o material, escreva em até 10 minutos tudo de que você se lembra sobre os conceitos das atividades de Teoria abaixo — um parágrafo breve para cada conceito.",
    "Releia o seu resumo (campo “Meu resumo” de cada Teoria) e o Bizu desta atividade.",
    "Responda aos itens de Certo/Errado e confira o que ficou fraco.",
  ];
}

export function revisaoFinalSteps(): string[] {
  return [
    "Revisão geral: passe pelos trechos abaixo usando apenas o seu resumo e o Bizu. Só abra o PDF para o que não lembrar.",
    "Anote o que ainda erra: isso vira prioridade nos cadernos finais.",
  ];
}

export function fixacaoSteps(aula: AulaRef, ranges: FixRange[], sourceLabel: (id: string) => string): string[] {
  const parts = ranges.map((r) => {
    const span = r.start === r.end ? `pág. ${r.start}` : `págs. ${r.start} a ${r.end}`;
    return r.sourceAula ? `${span} da ${sourceLabel(r.sourceAula)}` : `${span} desta aula`;
  });
  return [
    `Passe cerca de 1 hora fazendo e estudando as questões comentadas de ${aulaLabel(aula)}: seção “Questões Comentadas”, ${parts.join("; ")}.`,
    "Tente responder antes de ler o comentário. Leia o comentário de todas, inclusive das que acertar.",
  ];
}

// ---------------------------------------------------------------------------------------------------------------------
// Material próprio MentorIA: cada trecho é um capítulo de um volume em PDF (páginas do índice de pipeline/build_material.py).
// A diretriz trata do mesmo assunto da do material-base; só muda onde ler.

export type MaterialChoice = "mentoria" | "base";

export interface MaterialChapter {
  trecho: string;
  volumeId: string;
  volumeNumber: number;
  volumeTitle: string;
  subjectName: string;
  chapter: number;
  title: string;
  start: number;
  end: number;
  mapPage: number | null;
  reviewPage: number | null;
  questions: { pagina: number; ate: number } | null;
  /** "capítulo" (volume) ou "seção" (PDF de um grande tema do acervo); ausente = capítulo. */
  unit?: "capítulo" | "seção";
  /** Rótulo do PDF no acervo (título do grande tema); nos volumes, "Volume NN". */
  label?: string;
}

export const volumeLabel = (c: Pick<MaterialChapter, "volumeNumber" | "label">) =>
  c.label ?? `Volume ${String(c.volumeNumber).padStart(2, "0")}`;

const isSecao = (c: Pick<MaterialChapter, "unit">) => c.unit === "seção";
/** "Mapa do capítulo" / "Mapa da seção". */
const mapaDe = (c: Pick<MaterialChapter, "unit">) => (isSecao(c) ? "Mapa da seção" : "Mapa do capítulo");
/** "Mapa de revisão do volume" / "Mapa de revisão do material". */
const mapaRevisao = (c: Pick<MaterialChapter, "unit">) => `Mapa de revisão ${isSecao(c) ? "do material" : "do volume"}`;

/** Link do PDF, já na página (rota /material/<disciplina>/<mNN> ou /material/acervo/<disciplina>/<tema>). */
export const materialHref = (c: Pick<MaterialChapter, "volumeId">, page?: number | null) =>
  `/material/${c.volumeId}${page ? `#page=${page}` : ""}`;

const span = (a: number, b: number) => (a === b ? `pág. ${a}` : `págs. ${a} a ${b}`);

function byVolume(chs: MaterialChapter[]): MaterialChapter[][] {
  const groups = new Map<string, MaterialChapter[]>();
  for (const c of [...chs].sort((x, y) => x.volumeId.localeCompare(y.volumeId) || x.chapter - y.chapter)) {
    groups.set(c.volumeId, [...(groups.get(c.volumeId) ?? []), c]);
  }
  return [...groups.values()];
}

export interface MentoriaBlock extends TeoriaDirective {
  volumeId: string;
  firstPage: number;
}

/** Teoria pelo material próprio: um bloco por volume, um passo por capítulo. */
export function teoriaMentoria(chs: MaterialChapter[]): MentoriaBlock[] {
  return byVolume(chs).map((list) => ({
    heading: `${list[0].subjectName} · Material MentorIA · ${volumeLabel(list[0])}`,
    volumeId: list[0].volumeId,
    firstPage: list[0].start,
    pages: list.reduce((n, c) => n + (c.end - c.start + 1), 0),
    steps: list.map((c) =>
      `Leia ${isSecao(c) ? "a seção" : "o capítulo"} ${c.chapter}, ${q(c.title)}, da pág. ${c.start} à pág. ${c.end}: ${isSecao(c) ? "ela" : "ele"} abre na pág. ${c.start} com os objetivos`
      + (c.mapPage ? ` e termina no “${mapaDe(c)}” (pág. ${c.mapPage}), que resume os pontos que mais caem.` : "."),
    ),
  }));
}

/** Turbo: as páginas do material próprio ficam só para consulta. */
export function turboMentoriaStep(chs: MaterialChapter[]): string | null {
  if (!chs.length) return null;
  const parts = byVolume(chs).map((l) => `${volumeLabel(l[0])}, ${span(Math.min(...l.map((c) => c.start)), Math.max(...l.map((c) => c.end)))}`);
  return `Se um ponto ficar confuso, a teoria completa está no material MentorIA: ${parts.join("; ")}.`;
}

/** Revisão pelo material próprio: o Mapa do capítulo (ou da seção) de cada Teoria revista e o bloco dela no Mapa de revisão. */
export function revisaoMentoria(chs: MaterialChapter[]): string[] {
  return byVolume(chs).flatMap((l) => l.map((c) =>
    `${volumeLabel(c)} · ${c.unit ?? "capítulo"} ${c.chapter}, ${q(c.title)}: ${mapaDe(c)} na ${c.mapPage ? `pág. ${c.mapPage}` : `${span(c.start, c.end)}`}`
    + (c.reviewPage ? `; resumo no ${mapaRevisao(c)}, pág. ${c.reviewPage}` : "") + "."));
}

/** Fixação pelo material próprio: as questões comentadas dos capítulos da aula (o comentário vem logo abaixo de cada uma). */
export function fixacaoMentoria(chs: MaterialChapter[]): string[] {
  const withQ = chs.filter((c) => c.questions);
  if (!withQ.length) return [];
  const parts = byVolume(withQ).map((l) =>
    `${volumeLabel(l[0])}, “Questões comentadas”: ${l.map((c) => `${c.unit ?? "capítulo"} ${c.chapter} (${span(c.questions!.pagina, c.questions!.ate)})`).join("; ")}`);
  return [
    `Passe cerca de 1 hora fazendo e estudando as questões comentadas do material MentorIA: ${parts.join(" · ")}.`,
    "O comentário vem logo abaixo de cada questão: cubra-o, responda e só então confira. Leia o comentário de todas, inclusive das que acertar.",
  ];
}

export function questoesSteps(mixed: boolean, questions: number, limitMinutes: number): string[] {
  return [
    mixed
      ? `Caderno misto de ${questions} questões no padrão AOCP, sorteadas dos assuntos que você já estudou.`
      : `Caderno de ${questions} questões no padrão AOCP, sorteadas dos trechos de teoria vinculados a esta atividade.`,
    `Tempo limite: ${limitMinutes} minutos. O resultado é salvo e mostra seus pontos de atenção.`,
  ];
}
