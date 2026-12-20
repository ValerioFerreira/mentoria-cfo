"use client";

import { Loader2, Mail, X } from "lucide-react";
import { useEffect, useState, useTransition, type FormEvent } from "react";
import { Alert, Button } from "@/components/ui";
import { changeRegistrationEmail, type AdminActionResult } from "@/lib/admin/cadastros-actions";

export interface EmailModalEntry {
  id: string;
  name: string;
  email: string;
  /** tem conta liberada: pode receber uma nova senha no endereço novo */
  approved: boolean;
}

/** Troca do e-mail de um cadastro (conta, inscrição e contratação de uma vez), com reenvio opcional do acesso. */
export function EmailModal({ entry, onClose, onDone }: { entry: EmailModalEntry; onClose: () => void; onDone: (r: AdminActionResult) => void }) {
  const [email, setEmail] = useState(entry.email);
  const [resend, setResend] = useState(entry.approved);
  const [error, setError] = useState<string | null>(null);
  const [isPending, startTransition] = useTransition();

  useEffect(() => {
    const orig = document.body.style.overflow;
    document.body.style.overflow = "hidden";
    return () => {
      document.body.style.overflow = orig;
    };
  }, []);
  useEffect(() => {
    const onKeyDown = (e: KeyboardEvent) => {
      if (e.key === "Escape" && !isPending) onClose();
    };
    window.addEventListener("keydown", onKeyDown);
    return () => window.removeEventListener("keydown", onKeyDown);
  }, [isPending, onClose]);

  function submit(e: FormEvent) {
    e.preventDefault();
    setError(null);
    startTransition(async () => {
      const res = await changeRegistrationEmail(entry.id, email, resend);
      if (res.success) onDone(res);
      else setError(res.message);
    });
  }

  return (
    <div
      className="fixed inset-0 z-[70] m-0 flex items-center justify-center overflow-y-auto bg-ink/80 p-3 backdrop-blur-sm sm:p-6"
      role="dialog"
      aria-modal="true"
      aria-labelledby="modal-email-titulo"
      onClick={(e) => {
        if (e.target === e.currentTarget && !isPending) onClose();
      }}
    >
      <form onSubmit={submit} noValidate className="my-auto w-full max-w-lg overflow-hidden rounded-2xl border border-border bg-surface text-text shadow-2xl">
        <div className="flex items-center justify-between gap-3 border-b border-border/70 bg-surface-2/40 px-6 py-4">
          <div className="min-w-0">
            <h3 id="modal-email-titulo" className="font-display text-lg font-bold uppercase tracking-wide">Alterar e-mail</h3>
            <p className="truncate text-xs text-muted">{entry.name} · {entry.email}</p>
          </div>
          <button type="button" onClick={onClose} disabled={isPending} aria-label="Fechar" className="flex h-8 w-8 shrink-0 cursor-pointer items-center justify-center rounded-lg text-muted transition hover:bg-surface-3 hover:text-text">
            <X className="h-4 w-4" />
          </button>
        </div>
        <div className="space-y-4 p-6">
          {error && (
            <Alert tone="danger">
              <p className="text-xs font-semibold">{error}</p>
            </Alert>
          )}
          <label className="block space-y-1.5">
            <span className="text-sm font-semibold">Novo e-mail</span>
            <input
              type="email"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              autoFocus
              autoComplete="off"
              spellCheck={false}
              className="w-full rounded-xl border border-border bg-surface px-3 py-2.5 text-base"
            />
          </label>
          {entry.approved && (
            <label className="flex cursor-pointer items-start gap-2.5 text-sm">
              <input type="checkbox" checked={resend} onChange={(e) => setResend(e.target.checked)} className="mt-1 accent-primary" />
              <span>
                Enviar uma nova senha temporária para o novo e-mail
                <span className="block text-xs text-muted">A senha atual deixa de valer. Desmarque se a pessoa já entra no site normalmente.</span>
              </span>
            </label>
          )}
        </div>
        <div className="flex items-center justify-end gap-2 border-t border-border/70 bg-surface-2/40 px-6 py-4">
          <Button type="button" variant="secondary" size="sm" onClick={onClose} disabled={isPending}>Cancelar</Button>
          <Button type="submit" variant="primary" size="sm" disabled={isPending}>
            {isPending ? <Loader2 className="h-4 w-4 animate-spin" /> : <Mail className="h-4 w-4" />}
            {isPending ? "Salvando…" : "Salvar e-mail"}
          </Button>
        </div>
      </form>
    </div>
  );
}
