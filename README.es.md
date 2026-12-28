<h1 align="center">Wedding Auto Exposure para Lightroom Classic</h1>

<p align="center"><img src="images/banner.svg" alt="Wedding Auto Exposure para Lightroom Classic" width="100%"></p>

<div align="center">

[English](README.md) · [中文](README.zh-CN.md) · [हिन्दी](README.hi.md) · **Español** · [العربية](README.ar.md) · [Français](README.fr.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Română](README.ro.md)

</div>

Un plug-in gratuito que aprende la **exposición y el balance de blancos** de las fotos que ya editaste en una boda y los aplica al resto. Funciona con RAW y DNG, se ejecuta en tu PC y no sube nada.

<p align="center">
<a href="../../releases/latest/download/WeddingAutoExposure.zip"><img src="https://img.shields.io/badge/Descargar_para_Windows_%28ZIP%29-9A6420?style=for-the-badge&logo=windows&logoColor=white" alt="Descargar para Windows (ZIP)" height="46"></a>
&nbsp;
<a href="https://ko-fi.com/johhhnnysins"><img src="https://img.shields.io/badge/Inv%C3%ADtame_a_un_caf%C3%A9-FF5E5B?style=for-the-badge&logo=ko-fi&logoColor=white" alt="Invítame a un café" height="46"></a>
</p>

> [!NOTE]
> **Versión inicial (0.1).** Pruébalo primero con unas pocas fotos. Todos los cambios se pueden deshacer.

## Cómo funciona

![1. Edit 2. Learn 3. Apply](images/steps.svg)

## Instalación

1. Descarga el ZIP y extráelo en una carpeta que no vayas a mover, por ejemplo `Documents`.
2. En Lightroom Classic: **File → Plug-in Manager → Add** y elige la carpeta `WeddingAutoExposure.lrplugin`.
3. Los menús están en inglés. Las ventanas están en inglés o rumano.

## Uso

1. Edita unas **50 fotos** de todos los momentos del día: preparativos, ceremonia, exteriores, cena, baile. Mínimo 10.
2. Selecciónalas y elige **Library → Plug-in Extras → Learn from this wedding**. Te dice cuánto se equivoca en fotos que no ha visto.
3. Selecciona toda la boda y elige **Apply exposure and white balance**. Las fotos que editaste tú se omiten.
4. Revisa el resultado. Corrige lo que no te guste y repite Learn y Apply: se acercará más.
5. ¿No te convence? **Undo on selected photos** recupera tus valores anteriores. Además, cada foto recibe un snapshot antes del primer cambio.

## Sin el plug-in: línea de comandos y XMP

El ZIP también incluye `wae.exe`. Lee tus ediciones de los archivos `.xmp` que están junto a los RAW y escribe allí los valores nuevos. Los RAW nunca se modifican.

1. En Lightroom, pon una etiqueta de color a las fotos editadas, por ejemplo Red. Selecciona toda la boda y pulsa **Ctrl+S** para guardar los archivos XMP.
2. Abre PowerShell en la carpeta `WeddingAutoExposure.lrplugin\engine` y ejecuta:

   ```powershell
   .\wae.exe learn "D:\Weddings\June 14" --label Red
   .\wae.exe apply "D:\Weddings\June 14" --dry-run
   .\wae.exe apply "D:\Weddings\June 14"
   .\wae.exe undo  "D:\Weddings\June 14"
   ```

3. En Lightroom, selecciona las fotos y elige **Metadata → Read Metadata from Files**.

- `--label` debe coincidir con el texto de la etiqueta en tu Lightroom. Sin él, aprende de todas las fotos con exposición o balance de blancos modificados.
- Los DNG se omiten porque guardan los ajustes dentro del archivo. Para ellos usa el plug-in.
- Guarda los XMP antes de Apply. Una foto sin XMP recibe un archivo nuevo solo con estos valores, y al leerlo se pueden reemplazar otros ajustes del catálogo.

## Resultados

![0.65 → 0.42 → 0.33 → 0.32 → 0.29 → 0.27 EV](images/results.svg)

Con 50 fotos aprendidas, el error medio de exposición bajó de **0,65 EV a 0,29 EV**, y el 64 % de las fotos quedó a 0,3 EV o menos de la edición final.

El balance de blancos se aprende solo de la misma boda, porque una regla general no ayudó. Con 50 fotos, el error medio bajó un 28 % respecto a As Shot. Las fotos con una luz que nunca corregiste se quedan en As Shot.

## Hecho para bodas y bautizos

Ceremonias ortodoxas y católicas, iglesias oscuras, luz de ventana, exteriores, cena y baile, sin flash, con uno o con varios. Le muestras algunas fotos de cada luz y las sigue.

| Luz | Fotos | Sin editar | Después de 50 fotos |
|---|--:|--:|--:|
| Con flash | 960 | 0,77 | **0,27** |
| Sin flash | 699 | 0,50 | **0,30** |
| Bautizo × 2 | 340 | 0,95 | **0,29** |

Error medio de exposición, en EV. La cámara solo registra que se disparó un flash, no cuántos.

## Comparación con Aftershoot

Probé Aftershoot y una versión anterior de este plug-in en varias bodas. En exposición y balance de blancos, **el mío me resultó más fiable**, porque aprende la luz de la boda que estás editando. Es mi experiencia como fotógrafo, no una prueba independiente.

|  | Este plug-in | Aftershoot Edit |
|---|---|---|
| **Precio** | Gratis, código incluido | Desde 30 $ al mes |
| **Fotos para aprender tu estilo** | 10, idealmente 50, de la boda actual | Mínimo 2500, idealmente 5000 |
| **Qué ajusta** | Exposición, temperatura, matiz | Edición completa, además de recorte, enderezado y máscaras |
| **Selección y retoque** | No | Sí, en otros planes |
| **Funciona con** | Lightroom Classic o archivos XMP | Lightroom, Capture One y otros |
| **Sistema** | Windows; Mac sin probar | Windows y Mac |
| **Las fotos se quedan en tu equipo** | Sí | Sí |

Elige Aftershoot si quieres selección, retoque o una edición completa en una sola aplicación. Los datos de Aftershoot provienen de sus páginas de [precios](https://aftershoot.com/pricing/) y [ayuda](https://support.aftershoot.com/en/articles/9189902-how-to-build-your-first-professional-ai-profile), consultadas el 27 de diciembre de 2026.

## Qué se ha probado

| | |
|---|---|
| Predicción | 1659 fotos editadas de 8 bodas, un solo fotógrafo, cámaras Nikon. Con tu estilo y tu cámara puede variar. |
| Motor en Windows | Learn y Apply con archivos DNG reales, unos 0,3 segundos por foto la primera vez |
| Menús, ventanas, Undo | Pruebas automáticas con un Lightroom simulado. El autor también probó Learn, Apply y Undo en Lightroom Classic real. |
| Línea de comandos | Learn, Apply y Undo con 62 archivos NEF reales con XMP. **Aún no se ha probado a leer el resultado en Lightroom.** |
| Mac | Sin probar. Requiere Python e instalación desde el código. |

## Conviene saber

- Solo cambia Exposure, Temperature y Tint. El resto de tu edición no se toca.
- No sustituye a tu ojo: revisa las siluetas y otras fotos artísticas.
- Se omiten los JPEG y los RAW de sensores que no son Bayer, como Fujifilm X-Trans.
- Lo aprendido se guarda en `%APPDATA%\WeddingAutoExposure`. Actualizar el plug-in no lo borra.
- `engine.exe` no está firmado y Windows puede mostrar un aviso. Puedes leer el código aquí o compilarlo tú.

## Instalar desde el código

Requiere Python 3.12 o posterior.

```powershell
git clone https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure
cd lightroom-wedding-auto-exposure
powershell -ExecutionPolicy Bypass -File build.ps1
```

→ `build\zip\WeddingAutoExposure.lrplugin`

## Contribuir

Cuéntame en un [issue](../../issues) qué cámara y versión de Lightroom usas, y los dos valores EV que aparecen después de Learn. No publiques fotos de clientes, por favor.

## Licencia

[PolyForm Noncommercial 1.0.0](LICENSE). Gratis, también para tus propios trabajos pagados de foto y vídeo. Para venderlo, ofrecerlo como servicio o incluirlo en un producto comercial, pregunta antes en un [issue](../../issues). Algunas ideas vienen de [Calotype](https://github.com/tobiashaas/Calotype); consulta [NOTICE](NOTICE). Proyecto independiente, sin relación con Adobe.
