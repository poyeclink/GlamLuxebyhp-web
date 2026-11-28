# Kit de contenido con IA · Glam Luxe by HJ

Objetivo: que Hazell (o cualquier persona del equipo) produzca artes y textos de marca **sin diseñador**, con resultados consistentes.

Regla de oro: **la IA crea la escena, la marca la firma.** La IA genera fotos, fondos y textos; el logo, las tipografías y los precios se agregan después con los archivos reales.

## Archivos

| Archivo | Para qué |
|---|---|
| [prompts.md](prompts.md) | Prompts listos para copiar: imagen (Midjourney, ChatGPT, Gemini) y texto (captions, descripciones). |
| [brand.json](brand.json) | La marca en formato de datos (colores, fuentes, tono, reglas). Se puede pegar en cualquier IA o herramienta para darle contexto. |
| `../../public/brand/png/` | Logos PNG con fondo transparente para superponer sobre las artes. |
| `../brand-book.html` | Guía visual completa. |

## Flujo de 4 pasos

1. **Generar la imagen.** Copia el *Bloque de estilo* de `prompts.md` más una *Plantilla de escena*. Pide la imagen **sin texto ni logo** y con espacio libre donde irá el texto.
2. **Componer.** En Canva o Figma, abre la plantilla de la marca (o crea una con el formato de la red: post 1080×1080, story 1080×1920, banner 1920×800). Coloca la imagen, superpone el logo PNG real y escribe los textos con Bodoni Moda (título), Jost (texto) y Pinyon Script (una palabra de acento como máximo).
3. **Escribir el copy.** En ChatGPT o Claude, pega el *Contexto de marca para texto* y pide el caption con la plantilla correspondiente.
4. **Revisar** con el checklist de abajo antes de publicar.

### Configuración única recomendada

- **ChatGPT:** crea un GPT o un Proyecto llamado "Glam Luxe by HJ" y pega en sus instrucciones el *Contexto de marca para texto* y el *Bloque de estilo*. Sube como archivos de referencia `brand.json` y `public/brand/png/logo-principal-color-claro.png`.
- **Claude:** crea un Proyecto con las mismas instrucciones y archivos.
- **Midjourney:** guarda el bloque de estilo como sufijo con `/prefer suffix`, y usa una imagen de referencia de estilo (`--sref`) con 3 o 4 artes aprobadas cuando las tengas.
- **Canva:** crea un *Brand Kit* con los 3 colores principales (#0A0A0B, #1B6FB8, #5CB8F0), las 3 fuentes y los logos PNG.

## Checklist antes de publicar (8 puntos)

- [ ] **Color:** domina negro o blanco, el azul aparece solo como acento y no hay tonos cálidos u anaranjados.
- [ ] **Logo:** es el archivo real (nunca dibujado por la IA), en la versión correcta para el fondo, con espacio libre alrededor.
- [ ] **Producto fiel:** si es un producto real a la venta, la imagen lo muestra tal cual es (color, forma, herrajes). Si la IA lo alteró, usa la foto real.
- [ ] **Sin errores de IA:** manos, dedos, textos fantasma, letras deformes, simetrías raras.
- [ ] **Una sola idea y una sola acción** (comprar, ver colección, escribir por WhatsApp).
- [ ] **Tipografías de marca:** Bodoni Moda, Jost y Pinyon Script, y nada más.
- [ ] **Datos correctos:** precios, "mayoreo desde 6 piezas" y políticas (reserva de 3 días, venta final) tal como están en el sitio.
- [ ] **Idioma:** uno solo por pieza (español o inglés) y sin errores ortográficos.
