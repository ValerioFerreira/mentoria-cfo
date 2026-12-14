"use client";

import { useEffect, useState, useTransition } from "react";
import { Button } from "@/components/ui";
import { startSubjectPracticeQuiz } from "@/lib/quiz/practice-actions";
import { markSimuladoSeen } from "@/lib/simulado/actions";

/** Tira o aviso de "resultado novo" do menu quando o aluno abre o resultado. */
export function MarkSimuladoSeen({ id }: { id: string }) {
  useEffect(() => {
    void markSimuladoSeen(id);
  }, [id]);
  return null;
}

/** Abre um caderno curto do assunto no banco de questões. */
export function PracticeTopicButton({ subjectId, topic }: { subjectId: string; topic: string }) {
  const [pending, startTransition] = useTransition();
  const [error, setError] = useState<string | null>(null);
  return (
    <div className="shrink-0 text-right">
      <Button
        size="sm"
        variant="secondary"
        disabled={pending}
        onClick={() =>
          startTransition(async () => {
            const res = await startSubjectPracticeQuiz({ subjectId, topic, limit: 10 });
            if (res?.error) setError(res.error);
          })
        }
      >
        {pending ? "Abrindo..." : "Treinar"}
      </Button>
      {error && <p className="mt-1 max-w-48 text-xs text-primary">{error}</p>}
    </div>
  );
}
