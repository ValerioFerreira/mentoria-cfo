"use client";

import { X } from "lucide-react";
import Image from "next/image";
import { useRouter } from "next/navigation";
import { useEffect, useState, useSyncExternalStore } from "react";
import { createPortal } from "react-dom";
import { Button } from "@/components/ui";
import { dismissNotice } from "@/lib/notices-actions";

const noop = () => () => {};
function useIsClient() {
  return useSyncExternalStore(noop, () => true, () => false);
}

/**
 * Pop-up do lançamento dos PDFs do CFO BM: a arte de divulgação e o caminho para abrir o material. Aparece uma vez para
 * quem estuda para o CFO BM; é gravado como visto ao aparecer. Sem CPF e nome completo no perfil, o botão leva a eles
 * (os PDFs só abrem depois disso: nome e CPF vão no rodapé de cada página).
 */
export function CfoBmPdfModal({ noticeId, needsCpf, preview = false }: { noticeId: string; needsCpf: boolean; preview?: boolean }) {
  const router = useRouter();
  const [open, setOpen] = useState(true);
  const isClient = useIsClient();

  useEffect(() => {
    if (!preview) void dismissNotice(noticeId);
  }, [noticeId, preview]);

  useEffect(() => {
    if (!isClient) return;
    document.getElementById("cfo-bm-pdf-cta")?.focus();
    const onKey = (e: KeyboardEvent) => e.key === "Escape" && setOpen(false);
    window.addEventListener("keydown", onKey);
    return () => window.removeEventListener("keydown", onKey);
  }, [isClient]);

  if (!open || !isClient) return null;
  const go = (href: string) => {
    setOpen(false);
    router.push(href);
  };
  return createPortal(
    <div className="fixed inset-0 z-[100] flex items-end justify-center bg-black/60 p-3 backdrop-blur-sm sm:items-center sm:p-6" onClick={() => setOpen(false)}>
      <div
        role="dialog"
        aria-modal="true"
        aria-label="Os PDFs do CFO BM chegaram"
        onClick={(e) => e.stopPropagation()}
        className="rise relative flex max-h-full w-full max-w-md flex-col overflow-hidden rounded-3xl border border-white/10 bg-ink text-on-ink shadow-2xl"
      >
        <button
          type="button"
          onClick={() => setOpen(false)}
          aria-label="Fechar aviso"
          className="absolute right-3 top-3 z-10 cursor-pointer rounded-full bg-ink/70 p-1.5 text-on-ink transition hover:bg-ink"
        >
          <X className="h-5 w-5" aria-hidden />
        </button>
        <div className="min-h-0 overflow-y-auto">
          <Image
            src="/divulgacao/pdfs-cfo-bm.jpg"
            alt="Os PDFs do CFO BM chegaram: material exclusivo do Missão MentorIA, já no seu plano."
            width={1080}
            height={1350}
            priority
            className="h-auto w-full"
          />
        </div>
        <div className="space-y-3 px-5 pb-5 pt-4">
          {needsCpf && (
            <p className="text-sm leading-relaxed text-on-ink-muted">
              Para abrir os PDFs, informe uma única vez o seu <strong className="text-on-ink">CPF e nome completo</strong> no Perfil: eles vão no rodapé de cada página.
            </p>
          )}
          <div className="flex flex-col gap-2 sm:flex-row-reverse">
            <Button id="cfo-bm-pdf-cta" size="lg" className="flex-1" onClick={() => go(needsCpf ? "/perfil?cpf=necessario" : "/")}>
              {needsCpf ? "Informar CPF e nome" : "Ver minha missão de hoje"}
            </Button>
            <Button variant="onInk" size="lg" onClick={() => setOpen(false)}>
              Depois
            </Button>
          </div>
        </div>
      </div>
    </div>,
    document.body,
  );
}
