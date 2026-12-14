/** Simulados liberados só com SIMULADOS=on (a produção liga quando o dono mandar). */
export function simuladosEnabled(): boolean {
  return process.env.SIMULADOS === "on";
}
