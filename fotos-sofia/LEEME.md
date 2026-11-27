# Fotos de Sofía · qué poner acá

Dejá las fotos **en esta carpeta** con los nombres de la tabla. Después se corre:

```bash
python src/procesar-fotos.py
```

y el sitio queda con las fotos puestas, en los dos tamaños que pide, sin tocar una
línea de HTML. Los slots sin foto siguen mostrando el marcador «Foto pendiente».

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
