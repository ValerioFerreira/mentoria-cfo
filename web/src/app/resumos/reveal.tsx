"use client";

import { useEffect } from "react";

/** Revelação ao rolar: o que está fora da tela ganha data-wait (escondido) e, ao entrar, data-in. Sem JS, tudo aparece. */
export function RevealOnScroll({ selector }: { selector: string }) {
  useEffect(() => {
    if (!("IntersectionObserver" in window) || matchMedia("(prefers-reduced-motion: reduce)").matches) return;
    const els = [...document.querySelectorAll<HTMLElement>(selector)];
    const io = new IntersectionObserver(
      (entries) => {
        for (const e of entries) {
          if (!e.isIntersecting) continue;
          const el = e.target as HTMLElement;
          el.removeAttribute("data-wait");
          el.setAttribute("data-in", "");
          io.unobserve(el);
        }
      },
      { threshold: 0.18, rootMargin: "0px 0px -6% 0px" },
    );
    for (const el of els) {
      if (el.getBoundingClientRect().top < window.innerHeight * 0.94) continue; // já visível: não esconde
      el.setAttribute("data-wait", "");
      io.observe(el);
    }
    return () => io.disconnect();
  }, [selector]);
  return null;
}
