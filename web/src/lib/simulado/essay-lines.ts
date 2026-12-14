// Contagem de linhas da redação digitada, como se fosse a folha da versão definitiva.
// O editor usa fonte monoespaçada com a mesma largura, então a quebra na tela acompanha esta.

/** Caracteres por linha da folha (aproxima uma linha manuscrita em A4). */
export const ESSAY_CHARS_PER_LINE = 70;

/** Quebra o texto em linhas: cada parágrafo começa linha nova, a palavra não é partida (salvo se maior que a linha). */
export function wrapEssay(text: string, width: number = ESSAY_CHARS_PER_LINE): string[] {
  const lines: string[] = [];
  for (const paragraph of text.replace(/\r\n?/g, "\n").replace(/\t/g, " ").split("\n")) {
    if (!paragraph.trim()) continue; // linha em branco não gasta linha da folha
    // pedaços: palavra (com hífen como ponto de quebra) seguida dos espaços
    const tokens = paragraph.trimEnd().match(/[^\s-]*-+ *|[^\s-]+ *| +/g) ?? [];
    let line = "";
    for (let token of tokens) {
      if ((line + token.trimEnd()).length <= width) {
        line += token;
        continue;
      }
      if (line.trim()) lines.push(line.trimEnd());
      line = "";
      while (token.trimEnd().length > width) {
        lines.push(token.slice(0, width));
        token = token.slice(width);
      }
      line = token;
    }
    if (line.trim()) lines.push(line.trimEnd());
  }
  return lines;
}
