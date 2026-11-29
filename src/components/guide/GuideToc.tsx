"use client";

import { useEffect, useState } from "react";
import { ChevronDown } from "lucide-react";
import { cn } from "@/lib/utils";

type Section = { id: string; title: string };

export function GuideToc({ sections }: { sections: Section[] }) {
  const [activeId, setActiveId] = useState(sections[0]?.id);
  const [open, setOpen] = useState(false);

  useEffect(() => {
    const observer = new IntersectionObserver(
      (entries) => {
        const visible = entries.find((entry) => entry.isIntersecting);
        if (visible) setActiveId(visible.target.id);
      },
      { rootMargin: "-20% 0px -70% 0px" },
    );
    sections.forEach((section) => {
      const element = document.getElementById(section.id);
      if (element) observer.observe(element);
    });
    return () => observer.disconnect();
  }, [sections]);

  const active = sections.find((section) => section.id === activeId) ?? sections[0];

  const links = sections.map((section) => (
    <li key={section.id}>
      <a
        href={`#${section.id}`}
        onClick={() => setOpen(false)}
        aria-current={section.id === activeId ? "location" : undefined}
        className={cn(
          "block border-l-2 py-2 pl-4 text-sm transition-colors",
          section.id === activeId
            ? "border-accent font-medium text-foreground"
            : "border-transparent text-muted-foreground hover:text-foreground",
        )}
      >
        {section.title}
      </a>
    </li>
  ));

  return (
    <>
      <nav aria-label="Índice" className="sticky top-0 z-30 -mx-4 border-b border-border bg-background sm:-mx-6 lg:hidden">
        <button
          type="button"
          aria-expanded={open}
          onClick={() => setOpen((value) => !value)}
          className="flex min-h-12 w-full items-center justify-between gap-3 px-4 text-left text-sm font-medium text-foreground sm:px-6"
        >
          <span className="truncate">{active?.title}</span>
          <ChevronDown
            className={cn("h-4 w-4 shrink-0 transition-transform", open && "rotate-180")}
            aria-hidden="true"
          />
        </button>
        {open && (
          <ul className="absolute inset-x-0 top-full max-h-[70vh] overflow-y-auto border-b border-border bg-background px-4 py-2 shadow-lg sm:px-6">
            {links}
          </ul>
        )}
      </nav>

      <nav
        aria-label="Índice"
        className="sticky top-8 hidden max-h-[calc(100vh-4rem)] self-start overflow-y-auto lg:block"
      >
        <p className="eyebrow mb-3 text-muted-foreground">Índice</p>
        <ul>{links}</ul>
      </nav>
    </>
  );
}
