"""Exporta PNG del sistema de logo a public/brand/png usando Edge headless (sin dependencias extra).

Uso: python exportar_png.py   (después de generar_logo_set.py)
"""
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).parent
SRC = ROOT / "logo-set"
OUT = ROOT.parent / "public" / "brand" / "png"
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
INK = "0A0A0BFF"
CLEAR = "00000000"

# (svg, archivo de salida, ancho en px, alto en px o None = según proporción, fondo)
EXPORTS = [
    ("isotipo-color-oscuro", "icon-512.png", 512, 512, INK),
    ("isotipo-color-oscuro", "apple-touch-icon.png", 180, 180, INK),
    ("principal-cromado", "og-image.png", 1200, 630, INK),
    ("sello-cromado", "avatar-redes-1080.png", 1080, 1080, INK),
    ("principal-color-claro", "logo-principal-color-claro.png", 2000, None, CLEAR),
    ("principal-color-oscuro", "logo-principal-color-oscuro.png", 2000, None, CLEAR),
    ("principal-blanco", "logo-principal-blanco.png", 2000, None, CLEAR),
    ("principal-negro", "logo-principal-negro.png", 2000, None, CLEAR),
    ("horizontal-blanco", "logo-horizontal-blanco.png", 1600, None, CLEAR),
    ("horizontal-negro", "logo-horizontal-negro.png", 1600, None, CLEAR),
    ("sello-blanco", "sello-blanco.png", 1080, None, CLEAR),
    ("isotipo-blanco", "isotipo-blanco.png", 512, None, CLEAR),
    ("isotipo-color-oscuro", "isotipo-azul-hielo.png", 512, None, CLEAR),
]


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for svg, name, w, h, bg in EXPORTS:
        path = SRC / f"glamluxe-{svg}.svg"
        if h is None:
            vb = [float(v) for v in re.search(r'viewBox="([^"]+)"', path.read_text()).group(1).split()]
            h = round(w * vb[3] / vb[2])
        subprocess.run([EDGE, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                        f"--window-size={w},{h}", f"--default-background-color={bg}",
                        f"--screenshot={OUT / name}", path.as_uri()],
                       check=True, capture_output=True)
        print(f"{name} {w}x{h}")


if __name__ == "__main__":
    main()
