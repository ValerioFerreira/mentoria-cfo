// Formato da correção de redação gravada em SimuladoEssay.correction (escrito pelo corretor; conferido por
// pipeline/redacoes/validate_correcao.py antes de gravar).
export interface EssayCorrection {
  /** motivo da nota zero (fuga do tema, folha em branco...) */
  notaZero?: string | null;
  linhasConsideradas?: number;
  criterios?: { id: string; max: number; nota: number; justificativa: string }[];
  /** Cebraspe: erros de modalidade escrita contados na fórmula */
  erros?: { linha: number; trecho: string; tipo: string }[];
  nota?: number;
  anotacoes?: { linha: number; trecho: string; tipo: string; comentario: string; sugestao?: string }[];
  pontosFortes?: string[];
  prioridades?: string[];
  parecer?: string;
  reescritaExemplo?: string;
}
