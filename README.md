# Geles de agarosa

Habilidad de Codex y script de Python para convertir una captura cruda de electroforesis en un recorte rotulado y una imagen por carril. El JPG original se conserva intacto. Los rótulos quedan fuera de la imagen del gel.

## Instalación rápida en Codex

Pega esta línea en el chat de Codex.

```text
Instala la skill geles-agarosa desde https://github.com/Fguicbq/geles-agarosa para mi usuario.
```

### Desde la terminal

**Para todos tus proyectos**

```sh
npx skills add Fguicbq/geles-agarosa --skill geles-agarosa -a codex -g --copy
```

**Solo para el proyecto actual** · Ejecuta desde su carpeta.

```sh
npx skills add Fguicbq/geles-agarosa --skill geles-agarosa -a codex --copy
```

El comando `npx` requiere Node.js. Para probar la skill, adjunta una captura y escribe `$geles-agarosa`. El script requiere Python 3.11 o posterior y Pillow 10.1 o posterior. [Skills en Codex](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills) · [Skills CLI](https://github.com/vercel-labs/skills)

## Actualizar y proponer mejoras

Para actualizar esta skill, vuelve a ejecutar el comando de instalación del mismo ámbito. Si instalaste clonando el repositorio, ejecuta `git pull --ff-only` dentro de ese clon.

Para proponer una mejora, trabaja en una rama, modifica [SKILL.md](SKILL.md), el [script](scripts/rotular.py) o ambos, y reproduce IMG_5280 e IMG_5023 antes de abrir un pull request. Comprueba la ubicación del marcador, el orden de los carriles y la huella del original. Si el cambio afecta la geometría o el rotulado, incluye una figura que permita comparar el resultado.

## Ejemplos del laboratorio

Ambas capturas son de geles de PCR y se presentan con el encabezado «Gel de agarosa 1,5 %» según la convención LEV. Los rótulos M1–M11 numeran las posiciones visibles después del reflejo. Los pozos con señal tenue o sin banda visible conservan su número.

### IMG_5280 · Marcador de 1 kb

**Captura original**

<a href="examples/img-5280/original.jpg"><img src="examples/img-5280/original.jpg" width="820" alt="IMG_5280 original con marcador de 1 kb a la derecha"></a>

**Figura rotulada**

<a href="examples/img-5280/gel-rotulado.png"><img src="examples/img-5280/gel-rotulado.png" width="820" alt="IMG_5280 recortado con marcador de 1 kb a la izquierda y carriles M1 a M11"></a>

[Vista orientada con regla](examples/img-5280/vista-orientada.png) · [Recorte limpio](examples/img-5280/recorte.png) · [Configuración](examples/img-5280/configuracion.json) · [Carril del marcador](examples/img-5280/carriles/01-1-kb.png) · [Carril M1](examples/img-5280/carriles/02-m1.png)

### IMG_5023 · Marcador de 100 pb

**Captura original**

<a href="examples/img-5023/original.jpg"><img src="examples/img-5023/original.jpg" width="820" alt="IMG_5023 original con marcador de 100 pb a la derecha"></a>

**Figura rotulada**

<a href="examples/img-5023/gel-rotulado.png"><img src="examples/img-5023/gel-rotulado.png" width="820" alt="IMG_5023 recortado con marcador de 100 pb a la izquierda y carriles M1 a M11"></a>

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

## Referencia y créditos

Adaptamos a las necesidades del laboratorio el flujo de visualización y revisión de máscaras de **GelGenie para QuPath**. Sus capturas sirvieron como referencia para presentar las bandas y sus contornos. La segmentación y la cuantificación opcionales usan los modelos y el método de GelGenie. [Capturas de GelGenie en QuPath](https://github.com/mattaq31/GelGenie/tree/main/qupath-gelgenie/screenshots) · [Repositorio GelGenie](https://github.com/mattaq31/GelGenie) · [Artículo de GelGenie en Nature Communications](https://doi.org/10.1038/s41467-025-59189-0)
