#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
procesar-fotos.py · mete las fotos reales de Sofía en el sitio sin tocar el HTML.

El sitio espera 9 imágenes con nombres y tamaños fijos (800x1000 el retrato, 4:3 las
tarjetas, 1200x630 la de Open Graph). Este script agarra lo que haya en
`fotos-sofia/`, recorta al encuadre correcto, exporta los dos tamaños que pide el
`srcset` y deja los marcadores «Foto pendiente» en los huecos que falten.

Uso:
    python src/procesar-fotos.py                 # lee fotos-sofia/, escribe 02-sitio/assets/img/
    python src/procesar-fotos.py --dry-run       # sólo informa qué haría
    python src/procesar-fotos.py --destino /tmp/x

Nombres aceptados (la extensión da igual: .jpg .jpeg .png .webp):

    hero-retrato.jpg        → retrato principal (4:5, 800x1000)
    sofia-estudio.jpg       → sobre mí (1:1, 700x700)
    servicio-colorimetria   → tarjeta de servicio (4:3, 640x480)
    servicio-asesoria       → ídem
    servicio-guardarropa    → ídem
    caso-1 … caso-4         → las cuatro situaciones (4:3, 800x600)
    og-sofia.jpg            → imagen de Open Graph (1200x630)

Regla: **no se agranda una foto**. Si la fuente es más chica que el destino, se
exporta al tamaño de la fuente y se avisa: una foto estirada se ve peor que un
marcador honesto.
"""

import argparse
import sys
from pathlib import Path

from PIL import Image, ImageDraw

# HEIC/HEIF (fotos de iPhone) necesita un lector aparte. Si no está, el script sigue
# funcionando para JPG/PNG y avisa con un mensaje claro cuando aparece un .heic.
try:
    import pillow_heif

    pillow_heif.register_heif_opener()
    HAY_HEIC = True
except Exception:  # pragma: no cover - depende del entorno
    HAY_HEIC = False

RAIZ = Path(__file__).resolve().parent.parent
ENTRADA_POR_DEFECTO = RAIZ / "fotos-sofia"
DESTINO_POR_DEFECTO = RAIZ / "02-sitio" / "assets" / "img"

# slot → (ancho grande, alto grande, ancho chico, alto chico, enfoque vertical)
#   enfoque: 0 = arriba, 0,5 = centro, 1 = abajo. En un retrato la cara nunca está
#   en el centro geométrico: si se recorta al 0,5 en una foto vertical, la tarjeta
#   sale con la cara cortada a la altura de la boca. Por eso las verticales van
#   con enfoque bajo (toman desde arriba) y las fotos de objeto quedan al centro.
SLOTS = {
    "hero-retrato": (800, 1000, 440, 550, 0.38),
    "sofia-estudio": (700, 700, 385, 385, 0.35),
    "servicio-colorimetria": (640, 480, 352, 264, 0.12),
    "servicio-asesoria": (640, 480, 352, 264, 0.08),
    "servicio-guardarropa": (640, 480, 352, 264, 0.5),
    "caso-1": (800, 600, 440, 330, 0.5),
    "caso-2": (800, 600, 440, 330, 0.12),
    "caso-3": (800, 600, 440, 330, 0.5),
    "caso-4": (800, 600, 440, 330, 0.5),
    "og-sofia": (1200, 630, 0, 0, 0.4),
}

# Alias: lo que la persona pueda escribir razonablemente.
ALIAS = {
    "hero": "hero-retrato",
    "retrato": "hero-retrato",
    "retrato-principal": "hero-retrato",
    "sobre-mi": "sofia-estudio",
    "estudio": "sofia-estudio",
    "colorimetria": "servicio-colorimetria",
    "asesoria": "servicio-asesoria",
    "guardarropa": "servicio-guardarropa",
    "og": "og-sofia",
    "caso1": "caso-1",
    "caso2": "caso-2",
    "caso3": "caso-3",
    "caso4": "caso-4",
}

EXTENSIONES = {".jpg", ".jpeg", ".png", ".webp", ".bmp", ".tiff"}
EXTENSIONES_HEIC = {".heic", ".heif"}


def encuadrar(img: Image.Image, ancho: int, alto: int, enfoque: float) -> Image.Image:
    """Recorta al aspecto pedido sin deformar, y redimensiona (nunca agranda)."""
    objetivo = ancho / alto
    w, h = img.size
    actual = w / h

    if actual > objetivo:  # sobra ancho
        nuevo_w = int(round(h * objetivo))
        x0 = (w - nuevo_w) // 2
        img = img.crop((x0, 0, x0 + nuevo_w, h))
    elif actual < objetivo:  # sobra alto: se recorta según el enfoque
        nuevo_h = int(round(w / objetivo))
        y0 = int(round((h - nuevo_h) * enfoque))
        img = img.crop((0, y0, w, y0 + nuevo_h))

    if img.size != (ancho, alto):
        img = img.resize((ancho, alto), Image.LANCZOS)
    return img


def exportar(img: Image.Image, destino: Path, calidad: int = 82) -> None:
    destino.parent.mkdir(parents=True, exist_ok=True)
    img.convert("RGB").save(destino, "JPEG", quality=calidad, optimize=True, progressive=True)


def hoja_de_contacto(destino: Path, salida: Path) -> None:
    """Pega los slots en una sola imagen rotulada: se revisa todo de un vistazo."""
    celdas = []
    for slot in SLOTS:
        f = destino / f"{slot}.jpg"
        if f.exists():
            with Image.open(f) as im:
                miniatura = im.convert("RGB").copy()
            miniatura.thumbnail((260, 260), Image.LANCZOS)
            celdas.append((slot, miniatura))

    if not celdas:
        return

    ancho, alto, margen, pie = 280, 320, 10, 26
    columnas = 5
    filas = (len(celdas) + columnas - 1) // columnas
    hoja = Image.new("RGB", (columnas * ancho + margen, filas * alto + margen), (247, 245, 242))
    dibujo = ImageDraw.Draw(hoja)
    for i, (slot, img) in enumerate(celdas):
        cx = margen + (i % columnas) * ancho
        cy = margen + (i // columnas) * alto
        hoja.paste(img, (cx + (260 - img.width) // 2, cy))
        dibujo.text((cx + 4, cy + 268), slot, fill=(31, 58, 95))
    salida.parent.mkdir(parents=True, exist_ok=True)
    hoja.save(salida, "JPEG", quality=88)
    print(f"\nHoja de contacto: {salida}")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--entrada", default=str(ENTRADA_POR_DEFECTO))
    ap.add_argument("--destino", default=str(DESTINO_POR_DEFECTO))
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--contacto", action="store_true", help="genera una hoja de contacto con todos los slots")
    args = ap.parse_args()

    entrada, destino = Path(args.entrada), Path(args.destino)
    if not entrada.is_dir():
        print(f"No existe la carpeta de fotos: {entrada}", file=sys.stderr)
        print("Creala y poné ahí las fotos con los nombres del LEEME.", file=sys.stderr)
        return 2

    extensiones = set(EXTENSIONES)
    if HAY_HEIC:
        extensiones |= EXTENSIONES_HEIC

    disponibles, sin_lector, ignoradas = {}, [], []
    for f in sorted(entrada.iterdir()):
        if not f.is_file():
            continue
        suf = f.suffix.lower()
        if suf in EXTENSIONES_HEIC and not HAY_HEIC:
            sin_lector.append(f.name)
            continue
        if suf not in extensiones:
            continue
        clave = f.stem.lower().strip()
        clave = ALIAS.get(clave, clave)
        if clave in SLOTS:
            disponibles[clave] = f
        else:
            ignoradas.append(f.name)

    print(f"Entrada : {entrada}")
    print(f"Destino : {destino}{'   [DRY-RUN]' if args.dry_run else ''}")
    print(f"HEIC    : {'soportado' if HAY_HEIC else 'no soportado (convertir a JPG)'}\n")
    for nombre in ignoradas:
        print(f"  (ignorada, nombre desconocido: {nombre})")
    for nombre in sin_lector:
        print(f"  (no se pudo leer: {nombre} — es HEIC y falta pillow-heif, o pasalo a JPG)")

    hechas, faltan, avisos = [], [], []

    for slot, (aw, ah, bw, bh, enfoque) in SLOTS.items():
        if slot not in disponibles:
            faltan.append(slot)
            continue

        fuente = disponibles[slot]
        with Image.open(fuente) as original:
            img = original.convert("RGB")
            ow, oh = img.size

            # Tamaño nativo del recorte que llena el destino SIN agrandar.
            # El recorte tiene que cubrir el aspecto pedido: si la fuente es
            # apaisada, se recorta el ancho; si es vertical, el alto. Se compara
            # contra el destino y, si no alcanza, se exporta a lo que hay.
            if ow / oh > aw / ah:
                nativo_w, nativo_h = int(round(oh * aw / ah)), oh
            else:
                nativo_w, nativo_h = ow, int(round(ow * ah / aw))

            if nativo_w < aw or nativo_h < ah:
                avisos.append(
                    f"{slot}: la fuente da {nativo_w}x{nativo_h} útiles y el destino es "
                    f"{aw}x{ah}; se exporta sin agrandar (factor {aw / nativo_w:.2f}x)"
                )
                ancho_final, alto_final = nativo_w, nativo_h
            else:
                ancho_final, alto_final = aw, ah

            grande = encuadrar(img, ancho_final, alto_final, enfoque)
            if not args.dry_run:
                exportar(grande, destino / f"{slot}.jpg")

            if bw and bh:
                chico_ancho = min(bw, ancho_final)
                chico_alto = max(1, int(round(chico_ancho * ah / aw)))
                chico = encuadrar(img, chico_ancho, chico_alto, enfoque)
                if not args.dry_run:
                    exportar(chico, destino / f"{slot}-640.jpg")

        hechas.append((slot, fuente.name, f"{ow}x{oh}", f"{ancho_final}x{alto_final}"))

    print(f"{'slot':24} {'fuente':26} {'origen':12} {'salida':10}")
    print("-" * 76)
    for slot, fuente, origen, salida in hechas:
        print(f"{slot:24} {fuente:26} {origen:12} {salida:10}")

    if faltan:
        print(f"\nSin foto (sigue el marcador «Foto pendiente»): {', '.join(faltan)}")
    if avisos:
        print("\nAvisos:")
        for a in avisos:
            print(f"  · {a}")

    print(f"\n{len(hechas)}/{len(SLOTS)} slots con foto real.")
    if args.contacto and not args.dry_run and hechas:
        # En el repo la hoja va a 02-sitio/capturas/; con --destino externo (tests)
        # queda al lado de los archivos generados, sin ensuciar el sitio.
        salida = destino / "fotos-contacto.jpg"
        if destino.name == "img" and destino.parent.name == "assets":
            salida = destino.parent.parent / "capturas" / "fotos-contacto.jpg"
        hoja_de_contacto(destino, salida)
    if not args.dry_run and hechas:
        print("Siguiente paso:  python scripts/generar-sitio.py verificar  &&  bash scripts/verificar-todo.sh")
    return 0


if __name__ == "__main__":
    sys.exit(main())
