#!/usr/bin/env bash
# ==========================================================================
# scripts/aplicar-fotos.sh — mete las fotos reales en el sitio y verifica.
#
#   1. procesa fotos-sofia/  → 02-sitio/assets/img/ (los dos tamaños del srcset)
#   2. hoja de contacto      → 02-sitio/capturas/fotos-contacto.jpg
#   3. corre los 18 criterios del sitio
#
# Si algún criterio queda en rojo, NO sigas con el commit: mirá la hoja de
# contacto primero (recortes) y después los criterios (alt, peso, dominios).
#
# Uso:  bash scripts/aplicar-fotos.sh
# ==========================================================================
set -euo pipefail

DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$DIR"

PY="$(command -v python || command -v python3)"
if [[ -z "${PY}" ]]; then
  echo "No encontré un intérprete de Python." >&2
  exit 1
fi

if [[ ! -d fotos-sofia ]]; then
  echo "No existe fotos-sofia/. Creala y poné ahí las fotos (ver fotos-sofia/LEEME.md)." >&2
  exit 1
fi

echo "== 1/3  Procesando fotos =="
"$PY" src/procesar-fotos.py --contacto

echo
echo "== 2/3  Revisá los recortes en 02-sitio/capturas/fotos-contacto.jpg =="
echo "   (si alguna cara quedó cortada, se ajusta el encuadre y se vuelve a correr)"

echo
echo "== 3/3  Criterios del sitio nuevo =="
"$PY" scripts/generar-sitio.py verificar

echo
echo "Cuando esto esté bien:"
echo "   bash scripts/verificar-todo.sh     # los 6 gates del entregable"
echo "   git add -A && git commit -m 'feat(sitio): fotos reales de Sofía'"
