#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
limpiar-capturas.py · saca los restos de interfaz de Instagram de las fotos.

**Contexto y por qué existe.** Las primeras fotos que llegaron no eran fotos: eran
capturas de pantalla de la grilla de reels del perfil. Todas traen el icono de reels
en la esquina superior derecha, y algunas además botón de play, barra de historias,
flechas, burbuja de avatar o subtítulos quemados. Eso no puede ir en un sitio que
vende imagen personal.

**Qué hace.** Recorta las bandas donde vive cada artefacto. No inventa píxeles ni
rellena: corta. Si un artefacto está en el medio de la foto (el play de
servicio-guardarropa), no hay recorte posible y el archivo se deja pasar para que se
note: ese slot tiene que quedar con el marcador hasta que llegue la foto real.

**Qué NO arregla.** La resolución. Un recorte de 470 px sigue siendo 470 px. Estas
imágenes sirven para que el sitio se vea completo en una demo; para producción hacen
falta los originales del celular de Sofía.

Uso:
    python scripts/limpiar-capturas.py            # escribe en fotos-sofia/limpio/
    python scripts/limpiar-capturas.py --dry-run
"""

import argparse
import shutil
import sys
from pathlib import Path

from PIL import Image

RAIZ = Path(__file__).resolve().parent.parent

# Recortes medidos a ojo sobre cada captura, como fracción del ancho/alto.
#   derecha : banda del icono de reels (queda pegado al borde derecho)
#   abajo   : barra de progreso de historia, burbuja de avatar, subtítulos
#   izquierda: flecha de "siguiente historia"
#   arriba  : reservado, no hizo falta
# None = el artefacto está en el medio de la imagen: no se puede recortar.
RECORTES = {
    "hero-retrato": {"derecha": 0.09},
    "sofia-estudio": {"derecha": 0.05},         # flecha de "siguiente historia" en el borde
    "servicio-colorimetria": {"derecha": 0.09, "abajo": 0.14, "izquierda": 0.035},
    "servicio-asesoria": {"derecha": 0.09, "abajo": 0.24},
    "servicio-guardarropa": None,              # botón de play en el centro: no se arregla
    "caso-1": {"derecha": 0.09},
    "caso-2": {"derecha": 0.09},
    "caso-3": None,                            # marcas de terceros (CELINE, Chanel, Cartier...)
    "caso-4": None,                            # otra persona + formato de reel con fondo
    "og-sofia": {"derecha": 0.11},
}

EXTENSIONES = {".jpg", ".jpeg", ".png", ".webp"}

# Una foto puede servir para otra tarjeta que la que se llamaba el archivo.
# La cartera no ilustra «armario lleno, nada combinable»: va en «Marca personal»,
# que habla de proyectar solidez. El slot de guardarropa queda para la foto real
# de un placard.
SLOT_DESTINO = {"caso-1": "caso-3"}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--entrada", default=str(RAIZ / "fotos-sofia"))
    ap.add_argument("--salida", default=str(RAIZ / "fotos-sofia" / "limpio"))
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    entrada, salida = Path(args.entrada), Path(args.salida)
    if not entrada.is_dir():
        print(f"No existe {entrada}", file=sys.stderr)
        return 2
    if not args.dry_run:
        salida.mkdir(parents=True, exist_ok=True)

    procesadas, descartadas, sin_cambios = [], [], []

    for slot, recorte in RECORTES.items():
        origen = next(
            (f for f in entrada.iterdir()
             if f.is_file() and f.stem.lower() == slot and f.suffix.lower() in EXTENSIONES),
            None,
        )
        if origen is None:
            print(f"  {slot:24} (no está en {entrada.name}/)")
            continue

        if recorte is None:
            descartadas.append(slot)
            print(f"  {slot:24} DESCARTADA — el artefacto está en el medio o hay un problema de fondo")
            continue

        with Image.open(origen) as im:
            img = im.convert("RGB")
            w, h = img.size
            izq = int(round(w * recorte.get("izquierda", 0)))
            der = w - int(round(w * recorte.get("derecha", 0)))
            arr = int(round(h * recorte.get("arriba", 0)))
            aba = h - int(round(h * recorte.get("abajo", 0)))
            limpia = img.crop((izq, arr, der, aba))

        if not recorte:
            sin_cambios.append(slot)
            if not args.dry_run:
                shutil.copyfile(origen, salida / f"{SLOT_DESTINO.get(slot, slot)}.jpg")
            print(f"  {slot:24} {w}x{h} → {limpia.width}x{limpia.height}  (ya estaba limpia)")
        else:
            if not args.dry_run:
                limpia.save(salida / f"{SLOT_DESTINO.get(slot, slot)}.jpg", "JPEG", quality=92, optimize=True)
            procesadas.append(slot)
            destino_final = SLOT_DESTINO.get(slot)
            extra = f" → slot {destino_final}" if destino_final else ""
            print(f"  {slot:24} {w}x{h} → {limpia.width}x{limpia.height}  recorte {recorte}{extra}")

    print()
    print(f"Limpias con recorte : {len(procesadas)}")
    print(f"Ya estaban limpias  : {len(sin_cambios)}")
    if descartadas:
        print(f"Descartadas         : {len(descartadas)} → {', '.join(descartadas)}")
        print("  Esos slots tienen que quedar con el marcador «Foto pendiente» hasta que llegue la foto real.")
    print(f"\nSalida: {salida}")
    if not args.dry_run:
        print("Siguiente: python src/procesar-fotos.py --entrada fotos-sofia/limpio --contacto")
    return 0


if __name__ == "__main__":
    sys.exit(main())
