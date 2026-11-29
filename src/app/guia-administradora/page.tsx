import type { Metadata } from "next";
import { readFile } from "node:fs/promises";
import path from "node:path";
import type { ReactNode } from "react";
import Markdown, { type Components } from "react-markdown";
import remarkGfm from "remark-gfm";
import { LogoHorizontal } from "@/components/brand/Logo";
import { GuideToc } from "@/components/guide/GuideToc";

export const metadata: Metadata = {
  title: "Guía de la administradora",
  robots: { index: false, follow: false, nocache: true },
};

function textOf(node: ReactNode): string {
  if (typeof node === "string" || typeof node === "number") return String(node);
  if (Array.isArray(node)) return node.map(textOf).join("");
  if (node && typeof node === "object" && "props" in node) {
    return textOf((node as { props: { children?: ReactNode } }).props.children);
  }
  return "";
}

// Mismo criterio que GitHub: el índice del documento enlaza a "#1-entrar-al-panel".
function headingId(children: ReactNode) {
  return textOf(children)
    .toLowerCase()
    .replace(/[^\p{L}\p{N}\s-]/gu, "")
    .trim()
    .replace(/\s+/g, "-");
}

const components: Components = {
  h1: ({ children }) => (
    <h1 className="font-display text-4xl text-foreground sm:text-5xl">{children}</h1>
  ),
  h2: ({ children }) => (
    <h2
      id={headingId(children)}
      className="mt-14 scroll-mt-20 border-t lg:scroll-mt-8 border-border pt-10 font-display text-3xl text-foreground"
    >
      {children}
    </h2>
  ),
  h3: ({ children }) => (
    <h3 className="mt-8 font-display text-xl text-foreground">{children}</h3>
  ),
  p: ({ children }) => <p className="mt-4 leading-relaxed text-foreground">{children}</p>,
  ul: ({ children }) => (
    <ul className="mt-4 list-disc space-y-2 pl-6 leading-relaxed text-foreground">{children}</ul>
  ),
  ol: ({ children }) => (
    <ol className="mt-4 list-decimal space-y-2 pl-6 leading-relaxed text-foreground">{children}</ol>
  ),
  a: ({ href, children }) => (
    <a href={href} className="font-medium text-accent underline-offset-4 hover:underline">
      {children}
    </a>
  ),
  blockquote: ({ children }) => (
    <blockquote className="mt-6 rounded-xl border border-border bg-accent-soft px-5 py-3 text-foreground [&>p]:mt-2 [&>p:first-child]:mt-0">
      {children}
    </blockquote>
  ),
  hr: () => <hr className="my-10 border-border" />,
  code: ({ children }) => (
    <code className="rounded bg-muted px-1.5 py-0.5 text-[0.9em]">{children}</code>
  ),
  table: ({ children }) => (
    <div className="mt-6 overflow-x-auto rounded-xl border border-border">
      <table className="w-full min-w-[32rem] border-collapse text-left text-sm">{children}</table>
    </div>
  ),
  th: ({ children }) => (
    <th className="border-b border-border bg-muted px-4 py-3 font-medium text-foreground">
      {children}
    </th>
  ),
  td: ({ children }) => (
    <td className="border-b border-border px-4 py-3 align-top text-foreground">{children}</td>
  ),
};

export default async function AdminGuidePage() {
  const source = await readFile(path.join(process.cwd(), "docs", "GUIA-ADMINISTRADORA.md"), "utf8");
  // El primer h2 es el índice rápido dentro del propio texto: no se repite en el índice fijo.
  const sections = [...source.matchAll(/^## (.+)$/gm)]
    .slice(1)
    .map(([, title]) => ({ id: headingId(title), title }));

  return (
    <main className="mx-auto w-full min-w-0 max-w-5xl px-4 pb-24 pt-8 sm:px-6">
      <LogoHorizontal className="mb-8 h-9 w-auto" title="GlamLuxebyHJ" />
      <div className="lg:grid lg:grid-cols-[13rem_minmax(0,1fr)] lg:gap-10">
        <GuideToc sections={sections} />
        <article className="min-w-0 max-w-3xl">
          <Markdown remarkPlugins={[remarkGfm]} components={components}>
            {source}
          </Markdown>
        </article>
      </div>
    </main>
  );
}
