# Prueba del pipeline de fotos con imágenes sintéticas (no toca el sitio).
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image

RAIZ = Path(__file__).resolve().parent.parent
tmp = Path(tempfile.mkdtemp(prefix="fotos_test_"))
src, dst = tmp / "fotos", tmp / "out"
src.mkdir()

casos = {
    "hero-retrato.jpg": (1600, 1200),   # apaisada: hay que recortar a 4:5
    "sobre-mi.png": (1000, 1400),       # vertical: recorte cuadrado
    "colorimetria.webp": (2000, 1000),  # muy apaisada
    "caso-1.jpg": (900, 900),           # cuadrada
    "og.jpg": (600, 400),               # MÁS CHICA que 1200x630 -> debe avisar
    "nombre-raro.jpg": (500, 500),      # desconocido -> debe ignorarla
    "asesoria.heic": (1200, 1600),      # HEIC de iPhone -> debe leerlo
}
for nombre, (w, h) in casos.items():
    im = Image.new("RGB", (w, h), (31, 58, 95))
    im.paste(Image.new("RGB", (w // 3, h // 3), (188, 32, 75)), (w // 3, h // 3))
    if nombre.endswith(".heic"):
        try:
            import pillow_heif

            pillow_heif.register_heif_opener()
            im.save(src / nombre, format="HEIF")
        except Exception:
            print("(aviso: no se pudo generar el HEIC de prueba)")
    else:
        im.save(src / nombre)

r = subprocess.run(
    [sys.executable, str(RAIZ / "src" / "procesar-fotos.py"), "--entrada", str(src),
     "--destino", str(dst), "--contacto"],
    capture_output=True, text=True, encoding="utf-8",
)
print(r.stdout)
if r.stderr:
    print("STDERR:", r.stderr[-600:])
print("exit:", r.returncode)

print("\narchivos generados:")
for f in sorted(dst.iterdir()):
    with Image.open(f) as im:
        print(f"  {f.name:26} {str(im.size):12} {f.stat().st_size // 1024:4} KB")

# comprobaciones duras
esperado = {
    "hero-retrato.jpg": (800, 1000),
    "hero-retrato-640.jpg": (440, 550),
    "sofia-estudio.jpg": (700, 700),
    "servicio-colorimetria.jpg": (640, 480),
    "servicio-colorimetria-640.jpg": (352, 264),
    "servicio-asesoria.jpg": (640, 480),   # vino de un HEIC
    "caso-1.jpg": (800, 600),
    "og-sofia.jpg": (600, 315),  # no se agranda: se queda en el ancho de la fuente
}
fallos = []
for nombre, tam in esperado.items():
    f = dst / nombre
    if not f.exists():
        fallos.append(f"falta {nombre}")
        continue
    with Image.open(f) as im:
        if im.size != tam:
            fallos.append(f"{nombre}: {im.size} != {tam}")

if (dst / "nombre-raro.jpg").exists():
    fallos.append("procesó un nombre desconocido")

print("\nRESULTADO:", "OK" if not fallos else "FALLOS: " + "; ".join(fallos))
sys.exit(0 if not fallos else 1)
