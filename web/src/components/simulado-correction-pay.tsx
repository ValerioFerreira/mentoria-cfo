"use client";

import { Check, Copy, QrCode } from "lucide-react";
import { useCallback, useEffect, useState } from "react";
import { Alert, Button } from "@/components/ui";
import { checkCorrectionPayment, simulateCorrectionPaymentForTest, startCorrectionPayment } from "@/lib/simulado/actions";
import { extraCorrectionPrice } from "@/lib/simulado/extra";

type Pix = { qrCode: string | null; qrCodeBase64: string | null; expiresAt: Date | null };

const POLL_MS = 5000;

/**
 * Pagamento da correção da redação de um simulado extra, dentro da janela "Entregar a prova?". O Pix é gerado no servidor
 * (valor fixo); a tela confere sozinha a cada 5 s e libera a entrega quando o pagamento é confirmado.
 */
export function CorrectionPay({ simuladoId, testPay, onPaid }: { simuladoId: string; testPay: boolean; onPaid: () => void }) {
  const [pix, setPix] = useState<Pix | null>(null);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [copied, setCopied] = useState(false);
  const [checking, setChecking] = useState(false);

  const check = useCallback(async () => {
    setChecking(true);
    try {
      if (await checkCorrectionPayment(simuladoId)) onPaid();
    } finally {
      setChecking(false);
    }
  }, [simuladoId, onPaid]);

  useEffect(() => {
    if (!pix) return;
    const t = setInterval(() => void check(), POLL_MS);
    return () => clearInterval(t);
  }, [pix, check]);

  const generate = async () => {
    setBusy(true);
    setError(null);
    const r = await startCorrectionPayment(simuladoId);
    setBusy(false);
    if (r.ok) setPix(r.pix);
    else setError(r.error);
  };

  const copy = async () => {
    if (!pix?.qrCode) return;
    await navigator.clipboard.writeText(pix.qrCode);
    setCopied(true);
    setTimeout(() => setCopied(false), 2000);
  };

  return (
    <div className="space-y-3 rounded-xl border border-gold/50 bg-gold-soft/40 p-3 text-sm">
      <p>
        Este é um <strong>simulado extra</strong>: a correção da redação custa <strong>{extraCorrectionPrice()}</strong>. A entrega é
        liberada assim que o pagamento for confirmado.
      </p>
      {!pix ? (
        <Button onClick={() => void generate()} disabled={busy} className="w-full">
          <QrCode className="h-4 w-4" aria-hidden />
          {busy ? "Gerando o Pix..." : `Pagar ${extraCorrectionPrice()} com Pix`}
        </Button>
      ) : (
        <div className="space-y-2">
          {pix.qrCodeBase64 && (
            // eslint-disable-next-line @next/next/no-img-element -- QR em data URI devolvido pelo Mercado Pago
            <img src={`data:image/png;base64,${pix.qrCodeBase64}`} alt="QR Code do Pix da correção" className="mx-auto h-44 w-44 rounded-lg bg-white p-2" />
          )}
          <Button variant="secondary" onClick={() => void copy()} className="w-full">
            {copied ? <Check className="h-4 w-4" aria-hidden /> : <Copy className="h-4 w-4" aria-hidden />}
            {copied ? "Código copiado" : "Copiar o código Pix"}
          </Button>
          <p className="text-center text-xs text-muted">{checking ? "Conferindo o pagamento..." : "Aguardando o pagamento. A tela confere sozinha."}</p>
          <Button variant="ghost" size="sm" onClick={() => void check()} disabled={checking} className="w-full">
            Já paguei
          </Button>
        </div>
      )}
      {testPay && (
        <Button
          variant="ghost"
          size="sm"
          className="w-full"
          onClick={async () => {
            if (await simulateCorrectionPaymentForTest(simuladoId)) onPaid();
          }}
        >
          Simular pagamento (teste local)
        </Button>
      )}
      {error && <Alert tone="danger">{error}</Alert>}
    </div>
  );
}
