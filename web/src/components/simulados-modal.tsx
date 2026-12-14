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
 * Pop-up do lançamento dos simulados (peça A): aparece uma vez, no primeiro acesso de quem já pode fazer simulados, e é
 * gravado como visto ao aparecer.
 */
export function SimuladosModal({ noticeId, preview = false }: { noticeId: string; preview?: boolean }) {
  const router = useRouter();
  const [open, setOpen] = useState(true);
  const isClient = useIsClient();

  useEffect(() => {
    if (!preview) void dismissNotice(noticeId);
  }, [noticeId, preview]);

  useEffect(() => {
    if (!isClient) return;
    document.getElementById("simulados-cta")?.focus();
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
        aria-label="Chegaram os simulados"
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
            src="/divulgacao/simulados.jpg"
            alt="Chegaram os simulados: escolha a dificuldade, temas de redação inéditos, correção completa e redação corrigida no padrão da banca."
            width={1080}
            height={1350}
            priority
            className="h-auto w-full"
          />
        </div>
        <div className="space-y-3 px-5 pb-5 pt-4">
          <div className="flex flex-col gap-2 sm:flex-row-reverse">
            <Button id="simulados-cta" size="lg" className="flex-1" onClick={() => go("/simulados")}>
              Ver os simulados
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
