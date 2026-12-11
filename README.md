# Geles de agarosa

Habilidad de Codex y script de Python para convertir una captura cruda de electroforesis en un recorte rotulado y una imagen por carril. El JPG original se conserva intacto. Los rótulos quedan fuera de la imagen del gel.

## Añadir la habilidad a Codex

1. Verifica que puedes abrir este repositorio en GitHub. Para clonar un repositorio privado necesitas iniciar sesión con una cuenta que tenga acceso.
2. Clona el repositorio con el nombre de carpeta `geles-agarosa`. Para usarlo en todos tus proyectos, guárdalo en `~/.agents/skills/`. Para habilitarlo solo en un proyecto, guárdalo en `.agents/skills/` dentro de ese proyecto.
3. Abre Codex y escribe `$geles-agarosa` en el mensaje. Si la habilidad todavía no aparece, reinicia Codex y vuelve a buscarla.

Instalación personal en Windows con PowerShell

```powershell
$habilidades = Join-Path $env:USERPROFILE '.agents\skills'
New-Item -ItemType Directory -Force -Path $habilidades | Out-Null
git clone https://github.com/Fguicbq/geles-agarosa.git (Join-Path $habilidades 'geles-agarosa')
```

Instalación personal en macOS o Linux

```sh
mkdir -p "$HOME/.agents/skills"
git clone https://github.com/Fguicbq/geles-agarosa.git "$HOME/.agents/skills/geles-agarosa"
```

La carpeta `geles-agarosa` debe contener [SKILL.md](SKILL.md) y [scripts/rotular.py](scripts/rotular.py). Para probarla en Codex, adjunta una captura cruda y pide «Usa `$geles-agarosa` para recortar este gel y rotular sus carriles». La ejecución del script requiere Python 3.11 o posterior y Pillow 10.1 o posterior. [Documentación de habilidades de Codex](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills)

## Actualizar y proponer mejoras

Para incorporar los cambios publicados, ejecuta `git pull --ff-only` dentro de la copia instalada. Si ya tienes otra copia local llamada `geles-agarosa`, revisa cuál está seleccionando Codex al invocarla.

Para proponer una mejora, trabaja en una rama, modifica [SKILL.md](SKILL.md), el [script](scripts/rotular.py) o ambos, y reproduce IMG_5280 e IMG_5023 antes de abrir un pull request. Comprueba la ubicación del marcador, el orden de los carriles y la huella del original. Si el cambio afecta la geometría o el rotulado, incluye una figura que permita comparar el resultado.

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

[Ejemplo de IMG_5023 con la máscara de GelGenie y las tablas de cuantificación](examples/img-5023/gelgenie.md)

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

## Ajustar brillo y contraste de forma opcional

La salida habitual conserva los niveles tonales. Para ver una comparación como la de IMG_5280, ejecuta:

```powershell
python scripts/rotular.py rotular examples/img-5280/configuracion-ajuste.json salida-img-5280-ajustada
```

En `comparacion.png`, el recorte original queda arriba y el editado abajo, con idéntica alineación. Para decidir si conviene una curva en otra captura, el [modo automático](references/ajuste-visual.md) compara una banda tenue señalada con su fondo vecino y prueba primero los cambios más pequeños. Registra la decisión en `ajuste-visual.json`.

## Cuantificar bandas con GelGenie de forma opcional

Si necesitas comparar intensidades o estimar concentración, consulta las [buenas prácticas de captura y calibración](references/cuantificacion-gelgenie.md). El flujo abre GelGenie por separado, conserva el marcador y selecciona una banda principal por carril. Las bandas secundarias se incluyen solo cuando se solicitan. La máscara se puede obtener de la copia editada y la intensidad se mide sobre el recorte original.
