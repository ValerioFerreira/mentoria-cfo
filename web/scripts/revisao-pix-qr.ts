// QR Code do Pix de apoio do PDF de revisão semanal (quadro abaixo do sumário): Pix estático, sem valor fixo, com a chave
// PIX_KEY do web/.env (mesma de lib/pix.ts) e a mensagem "Apoio Revisao Semanal". Grava design/revisao/apoio/pix-qr.svg
// (fora do git); depois rode pipeline/build_revisao.py --concurso CBMPE_OFICIAL. Não imprime a chave.
//   npx tsx scripts/revisao-pix-qr.ts
import "dotenv/config";
import { mkdirSync, writeFileSync } from "node:fs";
import path from "node:path";
import QRCode from "qrcode";

function field(id: string, v: string) {
  return `${id}${String(v.length).padStart(2, "0")}${v}`;
}
function crc16(p: string) {
  let c = 0xffff;
  for (let i = 0; i < p.length; i++) {
    c ^= p.charCodeAt(i) << 8;
    for (let b = 0; b < 8; b++) c = c & 0x8000 ? ((c << 1) ^ 0x1021) & 0xffff : (c << 1) & 0xffff;
  }
  return c.toString(16).toUpperCase().padStart(4, "0");
}
const ascii = (s: string, n: number) => s.normalize("NFD").replace(/[̀-ͯ]/g, "").replace(/[^\x20-\x7e]/g, "").trim().slice(0, n);

async function main() {
  const key = process.env.PIX_KEY?.trim();
  if (!key) throw new Error("PIX_KEY ausente no web/.env");
  const body =
    field("00", "01") + field("01", "11") +
    field("26", field("00", "br.gov.bcb.pix") + field("01", key) + field("02", "Apoio Revisao Semanal")) +
    field("52", "0000") + field("53", "986") + field("58", "BR") +
    field("59", ascii(process.env.PIX_RECEIVER_NAME || "MENTORIA", 25)) + field("60", ascii(process.env.PIX_CITY || "RECIFE", 15)) +
    field("62", field("05", "REVISAOSEMANAL")) + "6304";
  const svg = await QRCode.toString(body + crc16(body), { type: "svg", errorCorrectionLevel: "M", margin: 0, color: { dark: "#0e1b2e", light: "#ffffff" } });
  const out = path.resolve(__dirname, "..", "..", "design", "revisao", "apoio", "pix-qr.svg");
  mkdirSync(path.dirname(out), { recursive: true });
  writeFileSync(out, svg);
  console.log(`QR gravado em ${out}`);
}
main();
