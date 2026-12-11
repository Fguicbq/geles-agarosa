# Cuantificación opcional con GelGenie

Usa este flujo cuando se pida medir intensidad o estimar masa o concentración. Requiere [GelGenie en QuPath](https://github.com/mattaq31/GelGenie/blob/main/qupath-gelgenie/README.md) o los modelos de GelGenie ejecutados por separado. El script de rotulado prepara las imágenes de entrada.

## Preparar el gel y la captura

- Registra el volumen real de muestra, la dilución, el volumen y la concentración del marcador, y la ficha con la masa de cada banda. La masa nominal del carril del marcador se reparte según las fracciones indicadas en la ficha. Usa solo el volumen de muestra para convertir masa a concentración.
- Incluye un marcador de tamaño y, cuando sea posible, al menos tres masas conocidas de un fragmento de tamaño parecido al de las muestras, en el mismo gel. Busca que las señales de referencia abarquen las señales de las muestras. Si las muestras son demasiado intensas, ensaya diluciones conocidas y comprueba que den resultados concordantes al corregir por su factor de dilución. [Guía de marcadores cuantitativos](https://documents.thermofisher.com/TFS-Assets/LSG/manuals/MAN0013021_MassRuler_DNALadder_RTU_UG.pdf)
- Conserva la captura original. Si el equipo lo permite, guarda un TIFF nativo de 16 bits y toma exposiciones que permitan ver el marcador sin recortar las bandas intensas. Revisa los canales usados para medir. Bajar el brillo de un JPG reasigna valores, incluidos los que ya llegaron al máximo.

## Segmentar y medir

1. Orienta y recorta el gel con el marcador primero. Guarda el recorte original y prepara, si ayuda, una copia con ajuste global y la misma geometría.
2. Ejecuta la segmentación de GelGenie sobre el original y, si hace falta, sobre la copia editada. Elige el ajuste que deja contornos continuos en el marcador y en las bandas principales. Revisa pozos, bordes y manchas. Para cuantificar, conserva **una sola banda de muestra por carril**, la de mayor señal integrada neta que tenga un contorno válido. Añade una banda secundaria solo si se pide expresamente. Un carril sin banda definida queda sin contorno de muestra.
3. Superpone la misma máscara sobre el original y el editado para comprobar la alineación. Mide las intensidades dentro de esa máscara en el **recorte original** y resta el fondo local. Registra el modelo, los parámetros de segmentación, el canal, el método de fondo y el criterio de saturación. En QuPath, la pestaña **Band Measurement** permite exportar las medidas de las bandas seleccionadas. [Manual de GelGenie](https://github.com/mattaq31/GelGenie/blob/main/qupath-gelgenie/README.md#band-quantification)
4. Ajusta señal neta frente a masa conocida y comprueba la respuesta en el intervalo de trabajo. Si hay suficientes referencias, reserva puntos para estimar el error de predicción. Interpola únicamente bandas sin recorte de señal que estén dentro del intervalo comprobado. Registra por separado la referencia más cercana por migración, la razón de señales y el estado de cada banda. Para convertir a concentración original, divide la masa estimada por el volumen de muestra cargado y multiplica por el factor de dilución. [Validación con escaleras de masa conocida](https://www.nature.com/articles/s41467-025-59189-0)

Una banda puede conservar detalle y superar la señal mayor del marcador. Si no se puede interpolar, registra el resultado como saturado, fuera de rango o con máscara dudosa, según corresponda. Las razones de señal en esos casos describen la captura. Consulta el [ejemplo IMG_5023](../examples/img-5023/gelgenie.md).
