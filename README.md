# Geles de agarosa

Habilidad de Codex y script de Python para convertir una captura cruda de electroforesis en un recorte rotulado y una imagen por carril. El JPG original se conserva intacto. Los rótulos quedan fuera de la imagen del gel.

## Ejemplos del laboratorio

Ambas capturas son de geles de PCR y se presentan con el encabezado «Gel de agarosa 1,5 %» según la convención LEV. Los rótulos M1–M11 numeran las posiciones visibles después del reflejo. Los pozos con señal tenue o sin banda visible conservan su número.

### IMG_5280 · Marcador de 1 kb

| Captura original | Figura rotulada |
| --- | --- |
| ![IMG_5280 original con marcador de 1 kb a la derecha](examples/img-5280/original.jpg) | ![IMG_5280 recortado con marcador de 1 kb a la izquierda y carriles M1 a M11](examples/img-5280/gel-rotulado.png) |

[Vista orientada con regla](examples/img-5280/vista-orientada.png) · [Recorte limpio](examples/img-5280/recorte.png) · [Configuración](examples/img-5280/configuracion.json) · [Carril del marcador](examples/img-5280/carriles/01-1-kb.png) · [Carril M1](examples/img-5280/carriles/02-m1.png)

### IMG_5023 · Marcador de 100 pb

| Captura original | Figura rotulada |
| --- | --- |
| ![IMG_5023 original con marcador de 100 pb a la derecha](examples/img-5023/original.jpg) | ![IMG_5023 recortado con marcador de 100 pb a la izquierda y carriles M1 a M11](examples/img-5023/gel-rotulado.png) |

[Vista orientada con regla](examples/img-5023/vista-orientada.png) · [Recorte limpio](examples/img-5023/recorte.png) · [Configuración](examples/img-5023/configuracion.json) · [Carril del marcador](examples/img-5023/carriles/01-100-pb.png) · [Carril M1](examples/img-5023/carriles/02-m1.png)

## Cómo funciona

1. **Orientar.** La vista previa muestra la captura completa con reglas en píxeles. Si el marcador está a la derecha, el espejo horizontal lo lleva a la izquierda y revierte el orden de los carriles.
2. **Recortar y enderezar.** La configuración indica el centro, las dimensiones y el ángulo. El recorte conserva los pozos y la zona de migración visible. En las dos capturas de ejemplo se aplicó un enderezado leve.
3. **Rotular.** Se indica el centro de cada pozo en el recorte. El marcador conserva su tipo y los carriles de muestra se numeran M1, M2, M3… o usan los identificadores declarados.
4. **Separar los carriles.** El script corta entre los centros de pozos adyacentes y guarda una tira PNG por carril. El archivo de trazabilidad guarda la huella SHA-256 del original, los parámetros geométricos y la correspondencia con la fila original de pozos.

## Reproducir un ejemplo

Requiere Python 3.11 o posterior y Pillow 10.1 o posterior. Ejecuta desde la raíz del repositorio.

```powershell
python -m pip install "Pillow>=10.1"
python scripts/rotular.py previsualizar examples/img-5280/original.jpg img-5280-vista.png --espejo
python scripts/rotular.py rotular examples/img-5280/configuracion.json salida-img-5280
python scripts/rotular.py rotular examples/img-5023/configuracion.json salida-img-5023
```

Usa nombres de salida nuevos en cada ejecución. Cada carpeta generada contiene `recorte.png`, `gel-rotulado.png`, `carriles/` con los 12 carriles y `trazabilidad.json`. El repositorio incluye dos tiras representativas por ejemplo. Para preparar otra captura con Codex, consulta [SKILL.md](SKILL.md).

El flujo termina en la presentación geométrica y el rotulado, con los niveles tonales de la captura.
