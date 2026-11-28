"""Genera el sistema de logo de Glam Luxe by HJ (SVG con texto a trazos) y lo publica en public/brand.

Uso: python generar_logo_set.py   (requiere: pip install fonttools uharfbuzz)
Después: python exportar_png.py   (PNG para favicon, redes y Open Graph)
"""
import shutil
from pathlib import Path

import uharfbuzz as hb
from fontTools.pens.boundsPen import ControlBoundsPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

ROOT = Path(__file__).parent
OUT = ROOT / "logo-set"
PUBLIC = ROOT.parent / "public" / "brand"

INK, WHITE, SAPPHIRE, ICE = "#0A0A0B", "#FFFFFF", "#1B6FB8", "#5CB8F0"
COLORWAYS = {
    "color-claro": (INK, SAPPHIRE),
    "color-oscuro": (WHITE, ICE),
    "negro": (INK, INK),
    "blanco": (WHITE, WHITE),
}

CROMADO_DEFS = (
    '<linearGradient id="chrome" x1="0" y1="0" x2="0" y2="1">'
    '<stop offset="0" stop-color="#FFFFFF"/><stop offset=".45" stop-color="#DCEFFB"/>'
    '<stop offset=".55" stop-color="#8FB6CF"/><stop offset="1" stop-color="#F4FAFF"/></linearGradient>'
    '<filter id="glow" x="-20%" y="-20%" width="140%" height="140%">'
    '<feGaussianBlur in="SourceAlpha" stdDeviation="6" result="b"/>'
    '<feFlood flood-color="#3FB4FF"/><feComposite in2="b" operator="in" result="g"/>'
    '<feMerge><feMergeNode in="g"/><feMergeNode in="g"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'
)


class Font:
    def __init__(self, file, variations=None):
        path = str(ROOT / "fonts" / file)
        self.hb = hb.Font(hb.Face(hb.Blob.from_file_path(path)))
        if variations:
            self.hb.set_variations(variations)
        tt = TTFont(path)
        self.upem = tt["head"].unitsPerEm
        self.cap = tt["OS/2"].sCapHeight

    def shape(self, text):
        buf = hb.Buffer()
        buf.add_str(text)
        buf.guess_segment_properties()
        hb.shape(self.hb, buf, {"kern": True, "liga": True})
        return list(zip(buf.glyph_infos, buf.glyph_positions))

    def width(self, text, size, tracking=0):
        glyphs = self.shape(text)
        return sum(p.x_advance for _, p in glyphs) * size / self.upem + tracking * (len(glyphs) - 1)

    def cap_mid(self, baseline, size):
        return baseline - self.cap * size / self.upem / 2


SERIF = Font("BodoniModa.ttf", {"wght": 600, "opsz": 11})
SCRIPT = Font("PinyonScript.ttf")


def ntos(v):
    return f"{v:.2f}".rstrip("0").rstrip(".")


class Logo:
    def __init__(self):
        self.items = []
        self.bounds = None

    def _grow(self, b):
        if b:
            self.bounds = b if not self.bounds else (
                min(self.bounds[0], b[0]), min(self.bounds[1], b[1]),
                max(self.bounds[2], b[2]), max(self.bounds[3], b[3]))

    def text(self, font, text, size, x, baseline, role="fg", anchor="middle", tracking=0):
        w = font.width(text, size, tracking)
        x -= {"start": 0, "middle": w / 2, "end": w}[anchor]
        s = size / font.upem
        svg, box = SVGPathPen(None, ntos=ntos), ControlBoundsPen(None)
        for info, pos in font.shape(text):
            m = (s, 0, 0, -s, x + pos.x_offset * s, baseline - pos.y_offset * s)
            font.hb.draw_glyph_with_pen(info.codepoint, TransformPen(svg, m))
            font.hb.draw_glyph_with_pen(info.codepoint, TransformPen(box, m))
            x += pos.x_advance * s + tracking
        self._grow(box.bounds)
        self.items.append(f'<path fill="{{{role}}}" d="{svg.getCommands()}"/>')
        return w

    def fit(self, font, text, width, x, baseline, role="fg", size=None):
        """Texto centrado que ocupa exactamente `width`: con `size` ajusta el tracking, sin él ajusta el tamaño."""
        if size:
            tracking = (width - font.width(text, size)) / (len(font.shape(text)) - 1)
            return self.text(font, text, size, x, baseline, role, tracking=tracking)
        return self.text(font, text, width / font.width(text, 1), x, baseline, role)

    def star(self, cx, cy, r, role="ac"):
        k = r / 10
        pts = [(0, -10), (1, -2), (2, -1), (10, 0), (2, 1), (1, 2), (0, 10), (-1, 2), (-2, 1), (-10, 0), (-2, -1), (-1, -2)]
        p = [f"{ntos(cx + a * k)} {ntos(cy + b * k)}" for a, b in pts]
        d = f"M{p[0]}" + "".join(f"C{p[i]} {p[i + 1]} {p[(i + 2) % 12]}" for i in range(1, 12, 3)) + "Z"
        self._grow((cx - r, cy - r, cx + r, cy + r))
        self.items.append(f'<path fill="{{{role}}}" d="{d}"/>')

    def gem(self, cx, top, width, stroke=7, role="ac"):
        """Diamante del logo. Geometría base: 334 de ancho x 237 de alto; `stroke` en unidades de esa base."""
        k = width / 334
        girdle, culet = top + 65 * k, top + 237 * k
        t = [cx - 112 * k + 56 * k * i for i in range(5)]
        g = [cx - 167 * k + 83.5 * k * i for i in range(5)]
        segments = [(t[0], top, t[4], top), (t[4], top, g[4], girdle), (g[4], girdle, cx, culet),
                    (cx, culet, g[0], girdle), (g[0], girdle, t[0], top), (g[0], girdle, g[4], girdle),
                    (t[0], top, g[1], girdle), (t[1], top, g[2], girdle), (t[2], top, g[1], girdle),
                    (t[2], top, g[3], girdle), (t[3], top, g[2], girdle), (t[4], top, g[3], girdle),
                    (g[1], girdle, cx, culet), (g[2], girdle, cx, culet), (g[3], girdle, cx, culet)]
        d = "".join(f"M{ntos(a)} {ntos(b)}L{ntos(c)} {ntos(e)}" for a, b, c, e in segments)
        sw = stroke * k
        self.raw(f'<path fill="none" stroke="{{{role}}}" stroke-width="{ntos(sw)}" stroke-linejoin="round" '
                 f'stroke-linecap="round" d="{d}"/>', (g[0] - sw, top - sw, g[4] + sw, culet + sw))
        self.star(t[4] - 4 * k, top - 14 * k, 34 * k, role)

    def raw(self, svg, bounds=None):
        self._grow(bounds)
        self.items.append(svg)

    def render(self, fg, ac, viewbox=None, pad=0.06, defs="", background=None, wrap=""):
        if viewbox is None:
            x0, y0, x1, y1 = self.bounds
            p = max(x1 - x0, y1 - y0) * pad
            viewbox = (x0 - p, y0 - p, x1 - x0 + 2 * p, y1 - y0 + 2 * p)
        vb = " ".join(f"{v:.1f}" for v in viewbox)
        body = "\n  ".join(i.format(fg=fg, ac=ac) for i in self.items)
        if wrap:
            body = f"<g {wrap}>\n  {body}\n  </g>"
        if background:
            x, y, w, h = viewbox
            body = f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{background}"/>\n  {body}'
        if defs:
            body = f"<defs>{defs}</defs>\n  {body}"
        return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}">\n  {body}\n</svg>\n'


def principal():
    logo, cx = Logo(), 687
    logo.gem(cx, 250, 334)
    logo.raw('<path stroke="{ac}" stroke-width="5" stroke-linecap="round" d="M80 448H552M822 448H1295M90 788H470M890 788H1285"/>',
             (80, 445, 1295, 791))
    logo.fit(SERIF, "GLAMLUXE", 1210, cx, 680, size=205)
    logo.fit(SCRIPT, "by HJ", 355, cx, 818, role="ac")
    return logo, None


def horizontal():
    logo = Logo()
    logo.gem(70, 34, 140, stroke=9)
    w = logo.text(SERIF, "GLAMLUXE", 74, 172, 104, anchor="start", tracking=5)
    logo.text(SCRIPT, "by HJ", 58, 172 + w, 156, role="ac", anchor="end")
    return logo, None


def wordmark():
    logo, cx = Logo(), 687
    logo.raw('<path stroke="{ac}" stroke-width="5" stroke-linecap="round" d="M90 788H470M890 788H1285"/>', (90, 785, 1285, 791))
    logo.fit(SERIF, "GLAMLUXE", 1210, cx, 680, size=205)
    logo.fit(SCRIPT, "by HJ", 355, cx, 818, role="ac")
    return logo, None


def sello():
    logo = Logo()
    logo.raw('<circle cx="150" cy="150" r="140" fill="none" stroke="{ac}" stroke-width="3"/>', (8, 8, 292, 292))
    logo.gem(150, 66, 120, stroke=9)
    logo.fit(SERIF, "GLAMLUXE", 196, 150, 205, size=38)
    logo.fit(SCRIPT, "by HJ", 84, 150, 246, role="ac")
    return logo, (0, 0, 300, 300)


def isotipo():
    logo = Logo()
    logo.gem(50, 26, 84, stroke=16)
    return logo, (0, 0, 100, 100)


PIECES = {
    "principal": (principal, "Logo oficial completo. Hero de la Home, portadas, campañas, empaque, piezas grandes."),
    "horizontal": (horizontal, "Header del sitio, emails, facturas, firmas: espacios anchos y bajos."),
    "wordmark": (wordmark, "Nombre sin diamante: pies de página, etiquetas textiles, cuando el diamante ya aparece cerca."),
    "sello": (sello, "Foto de perfil en redes, stickers, sello de empaque, marca de agua."),
    "isotipo": (isotipo, "Diamante solo: favicon, icono de app, loader, detalle gráfico."),
}
CROMADO = ("principal", "sello")


def overview(files):
    cards = []
    for piece, (_, use) in PIECES.items():
        names = [cw for cw in COLORWAYS] + (["cromado"] if piece in CROMADO else [])
        tiles = "".join(
            f'<figure class="{"lt" if cw in ("color-claro", "negro") else "dk"}">'
            f'<img src="{files[piece, cw]}" alt="{piece} {cw}"><figcaption>{cw}</figcaption></figure>'
            for cw in names)
        cards.append(f'<section><h2>{piece}</h2><p>{use}</p><div class="row">{tiles}</div></section>')
    return f"""<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Glam Luxe by HJ · Sistema de logo</title>
<style>
body{{font-family:system-ui,sans-serif;background:#f4f4f5;color:{INK};margin:0;padding:48px 24px}}
main{{max-width:1300px;margin:auto;display:flex;flex-direction:column;gap:48px}}
h1{{font-weight:500;letter-spacing:.06em;margin:0}} h2{{font-size:13px;letter-spacing:.2em;text-transform:uppercase;margin:0}}
p{{color:#52525b;font-size:14px;line-height:1.6;margin:6px 0 0;max-width:760px}}
.row{{display:grid;grid-template-columns:repeat(5,1fr);gap:12px;margin-top:14px}}
figure{{margin:0;border-radius:12px;height:200px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px;padding:20px}}
figure img{{max-width:100%;max-height:130px}} figcaption{{font-size:11px;color:#71717a}}
.lt{{background:#fff;border:1px solid #e4e4e7}} .dk{{background:{INK}}}
@media(max-width:900px){{.row{{grid-template-columns:repeat(2,1fr)}}}}
</style></head><body><main>
<header><h1>Glam Luxe by HJ · Sistema de logo</h1>
<p>5 piezas × 4 versiones de color, más la versión cromada del principal y del sello. Texto convertido a trazos: no dependen de fuentes.
Copia lista para la web en <code>public/brand/</code>.</p></header>
{"".join(cards)}
</main></body></html>
"""


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    files = {}
    for piece, (build, _) in PIECES.items():
        logo, viewbox = build()
        for cw, (fg, ac) in COLORWAYS.items():
            files[piece, cw] = f"glamluxe-{piece}-{cw}.svg"
            (OUT / files[piece, cw]).write_text(logo.render(fg, ac, viewbox), encoding="utf-8")
        if piece in CROMADO:
            files[piece, "cromado"] = f"glamluxe-{piece}-cromado.svg"
            svg = logo.render("url(#chrome)", "#7FD3FF", viewbox, defs=CROMADO_DEFS, background=INK, wrap='filter="url(#glow)"')
            (OUT / files[piece, "cromado"]).write_text(svg, encoding="utf-8")
    (OUT / "index.html").write_text(overview(files), encoding="utf-8")

    PUBLIC.mkdir(parents=True, exist_ok=True)
    for name in files.values():
        shutil.copy(OUT / name, PUBLIC / name)
    print(f"{len(files)} SVG en {OUT} y {PUBLIC}")


if __name__ == "__main__":
    main()
