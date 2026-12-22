/**
 * PDFs de revisão semanal gratuitos (mapas e resumos do edital inteiro, lidos em 7 dias e relidos toda semana), servidos na
 * página pública /resumos (PDFs em /resumos-gratis/<arquivo>.pdf) sem cadastro, sem carimbo e sem CPF (livre reprodução, decisão do dono).
 * Gerados por pipeline/build_revisao.py --concurso <K> em material-pdf/revisao/<arquivo>.pdf; na produção, no R2 com a
 * chave material/revisao/<arquivo>.pdf (web/scripts/material-r2.ts --revisao).
 * Ao remontar um PDF: reenvie-o ao R2 e atualize aqui o tamanho e a versão (a versão troca o endereço e fura o cache).
 */
export type ResumoGratis = {
  arquivo: string;
  titulo: string;
  tamanho: string;
  versao: string;
  capa: string;
};

export const RESUMOS_GRATIS: readonly ResumoGratis[] = [
  { arquivo: "cfo-bm", titulo: "CFO BM", tamanho: "8,8 MB", versao: "20261221", capa: "/divulgacao/resumos/capa-cfo-bm.jpg" },
  { arquivo: "cfoa", titulo: "CFOA BM", tamanho: "4,5 MB", versao: "20261221", capa: "/divulgacao/resumos/capa-cfoa.jpg" },
  { arquivo: "cfo-pm", titulo: "CFO PM", tamanho: "8,1 MB", versao: "20261221", capa: "/divulgacao/resumos/capa-cfo-pm.jpg" },
  { arquivo: "cfhp-bm", titulo: "CFHP BM", tamanho: "5,9 MB", versao: "20261221", capa: "/divulgacao/resumos/capa-cfhp-bm.jpg" },
  { arquivo: "cfhp-pm", titulo: "CFHP PM", tamanho: "4,4 MB", versao: "20261221", capa: "/divulgacao/resumos/capa-cfhp-pm.jpg" },
  { arquivo: "agente-pcpe", titulo: "Agente PCPE", tamanho: "6,3 MB", versao: "20261222", capa: "/divulgacao/resumos/capa-agente-pcpe.jpg" },
];

/** Concursos que ainda vão ganhar o PDF (cartão "Em breve"). */
export const RESUMOS_EM_BREVE: readonly string[] = [];

export function resumoHref(r: ResumoGratis): string {
  return `/resumos-gratis/${r.arquivo}.pdf?v=${r.versao}`;
}

/** Arquivo pedido na rota ("cfo-bm.pdf") → PDF da lista; qualquer outro nome é recusado. */
export function resumoPorArquivo(nome: string): ResumoGratis | null {
  const base = nome.endsWith(".pdf") ? nome.slice(0, -4) : nome;
  return RESUMOS_GRATIS.find((r) => r.arquivo === base) ?? null;
}
