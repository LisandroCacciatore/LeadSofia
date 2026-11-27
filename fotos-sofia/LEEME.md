# Fotos de Sofía · qué poner acá

Dejá las fotos **en esta carpeta** con los nombres de la tabla. Después, **un solo comando**:

```bash
bash scripts/aplicar-fotos.sh
```

Ese comando procesa las fotos, arma una **hoja de contacto** para revisar los recortes de un
vistazo (`02-sitio/capturas/fotos-contacto.jpg`) y corre los 18 criterios del sitio. Los slots
sin foto siguen mostrando el marcador «Foto pendiente».

Si preferís ir paso a paso:

```bash
python src/procesar-fotos.py --contacto   # sólo procesar
python scripts/generar-sitio.py verificar # sólo verificar
```

## Estado de las fotos (27 de noviembre de 2026)

| Slot | Estado |
|---|---|
| `hero-retrato` | ✅ puesta (provisoria) |
| `sofia-estudio` | ✅ puesta (la mejor del lote) |
| `servicio-colorimetria` | ✅ puesta (provisoria) |
| `servicio-asesoria` | ✅ puesta (provisoria) |
| `servicio-guardarropa` | ⛔ falta — tiene un botón de play en el medio |
| `caso-1` (Guardarropa) | ⛔ falta — no hay foto de un placard |
| `caso-2` (Trabajo) | ✅ puesta |
| `caso-3` (Marca personal) | ✅ puesta (la cartera) |
| `caso-4` (Actualización) | ⛔ falta |
| `og-sofia` | ✅ puesta |

**Lo que llegó eran capturas de pantalla, no fotos.** Las diez traían el icono de reels de
Instagram arriba a la derecha, y tres además botón de play, barra de historias, flechas o
subtítulos quemados. `scripts/limpiar-capturas.py` recorta esos restos; tres no se pudieron
rescatar y quedaron con el marcador.

**Y ninguna pasa de 601 px de ancho**, cuando el sitio pide 800. El pipeline **no las agranda**:
avisa el factor que falta (1,16× a 2,88×). En pantalla se ven bien porque el navegador las escala,
pero para la entrega final hacen falta los originales del celular de Sofía.

**Para cerrar:** las 3 fotos que faltan (placard armado, un look de trabajo real, y algo de
«actualización de estilo») **más los originales** de las 7 que ya están, sin captura de pantalla.

## Autorización

**2026-11-10 · autorización verbal de Sofía Strafile**, presente en la conversación, para usar sus
fotos y sus testimonios en el sitio. Alcanza para trabajar y para publicar el preview.

Cuando puedas, formalizalo con un mensaje de ella (sirve un WhatsApp): *«Autorizo a usar mis fotos
y los testimonios que te pase en el sitio sofiastrafile.com.ar»*. Se guarda una captura en
`00-auditoria/remedicion-2026-11/` y el tema queda cerrado para producción.

## Qué foto va en cada lugar

| Nombre del archivo | Dónde se ve | Encuadre | Mínimo |
|---|---|---|---|
| `hero-retrato.jpg` | portada, al lado del titular | **vertical**, de la cintura para arriba, mirando a cámara, fondo limpio | 800 × 1000 |
| `sofia-estudio.jpg` | sección «Sobre mí» | **cuadrada**, ella trabajando: con cartas de color, telas o un perchero | 700 × 700 |
| `servicio-colorimetria.jpg` | tarjeta de servicio | **horizontal**, abanico de cartas de color / muestras sobre tela | 640 × 480 |
| `servicio-asesoria.jpg` | tarjeta de servicio | **horizontal**, eligiendo prendas en un perchero (sola o con una clienta) | 640 × 480 |
| `servicio-guardarropa.jpg` | tarjeta de servicio | **horizontal**, outfits armados / placard ordenado por paleta | 640 × 480 |
| `caso-1.jpg` … `caso-4.jpg` | las cuatro «situaciones» | **horizontal**, detalles: manos con muestras, un look completo, texturas, un espejo | 800 × 600 |
| `og-sofia.jpg` | lo que se ve al compartir el link | **horizontal**, un buen retrato con aire a los costados | 1200 × 630 |

Las extensiones `.jpg`, `.jpeg`, `.png` y `.webp` dan igual. También se aceptan los
nombres cortos: `hero`, `sobre-mi`, `colorimetria`, `asesoria`, `guardarropa`, `og`.

## Cómo pedírselas (texto para mandarle)

> Sofía, para el sitio necesito **9 fotos tuyas**, no de banco de imágenes: la
> asesoría de imagen se vende con tu cara y tu trabajo.
>
> - 1 vertical tuya de la cintura para arriba, mirando a cámara, fondo liso
> - 1 cuadrada tuya trabajando (cartas de color, telas o perchero)
> - 3 horizontales: cartas de color, eligiendo prendas, y un guardarropa armado
> - 4 horizontales de detalles: manos con muestras, un look completo, texturas, espejo
> - 1 horizontal para cuando se comparte el link
>
> **Mandálas como DOCUMENTO por WhatsApp**, no como foto: WhatsApp comprime las fotos
> y se pierde calidad. Si las tenés en el celular, elegí «Documento» al adjuntar.

## Reglas

1. **No se agranda nada.** Si una foto es más chica que el mínimo, el script lo avisa y
   exporta al tamaño real: estirada se ve peor que el marcador honesto.
2. **Sin filtros fuertes ni marcas visibles** de otras marcas de ropa.
3. **Los originales no se versionan**: `fotos-sofia/` está en `.gitignore`. Al repo sólo
   entran los archivos procesados de `02-sitio/assets/img/`.
4. **iPhone (HEIC):** si el archivo no abre, convertirlo a JPG antes
   (`Fotos → Compartir → Copiar` en Mac, o cualquier conversor en el celular).
