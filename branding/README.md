# Branding · Glam Luxe by HJ

| Ruta | Contenido |
|---|---|
| `brand-book.html` | Brand book visual: esencia, logo, color, tipografía, elementos, dirección de arte, voz, aplicaciones. |
| `kit-ia/` | Kit para producir contenido con IA (flujo, prompts, `brand.json`). |
| `logo-set/` | Fuente del sistema de logo (SVG + `index.html` de vista general). |
| `../public/brand/` | **Copia para la web**: SVG de todas las piezas, `icon.svg` y `png/`. |
| `generar_logo_set.py` | Regenera todos los SVG desde las fuentes (`pip install fonttools uharfbuzz`). |
| `exportar_png.py` | Regenera los PNG con Edge headless. |
| `fonts/` | Bodoni Moda y Pinyon Script (OFL). |
| `propuestas/`, `logo-referencia.webp` | Exploraciones descartadas e histórico. |

## Guía para el desarrollador

Todos los SVG tienen el texto convertido a trazos (sin dependencias de fuentes) y solo `viewBox`, así que escalan con CSS.

| Lugar | Archivo (`/brand/...`) |
|---|---|
| Header tienda (fondo claro) | `glamluxe-horizontal-color-claro.svg` · alto recomendado 40–48px |
| Header en fondo oscuro / admin | `glamluxe-horizontal-color-oscuro.svg` |
| Footer | `glamluxe-wordmark-color-claro.svg` o `-color-oscuro.svg` |
| Hero de la Home (fondo negro) | `glamluxe-principal-cromado.svg` |
| Login / registro / acceso-admin | `glamluxe-principal-color-claro.svg` |
| Favicon | `icon.svg` (copiar a `src/app/icon.svg`, convención de Next.js) |
| Apple touch icon | `png/apple-touch-icon.png` (copiar a `src/app/apple-icon.png`) |
| Open Graph / compartir link | `png/og-image.png` 1200×630 (copiar a `src/app/opengraph-image.png`) |
| Emails transaccionales | `png/logo-horizontal-blanco.png` sobre banda negra (los clientes de correo no soportan SVG de forma fiable) |
| Loader / estados vacíos | `glamluxe-isotipo-color-claro.svg` |

Ejemplo:

```tsx
import Image from "next/image";

<Image src="/brand/glamluxe-horizontal-color-claro.svg" alt="Glam Luxe by HJ" width={220} height={72} priority />
```

Tokens de color para `src/app/globals.css` (sustituyen la paleta neutra; ver `kit-ia/brand.json`):
`--primary: #0A0A0B` · `--accent: #1B6FB8` (sobre blanco) / `#5CB8F0` (sobre negro) · `--muted: #F4F4F5` · `--muted-foreground: #52525B`.
Fuentes con `next/font/google`: `Bodoni_Moda` (display), `Jost` (body), `Pinyon_Script` (acentos).
