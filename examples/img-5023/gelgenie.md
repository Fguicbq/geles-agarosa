# IMG_5023 con GelGenie

La máscara conserva una banda principal en cada carril de **M1 a M6** y las 12 bandas del marcador. Los carriles restantes no tienen una banda principal definida. Los contornos dorados identifican las referencias de migración más cercana.

![Recorte original arriba, editado abajo y la misma máscara de bandas principales en ambos paneles](comparacion-gelgenie.png)

## Reproducir la preparación

Desde la raíz del repositorio, usa la [captura original](original.jpg) y la configuración del ejemplo.

```powershell
python scripts/rotular.py rotular examples/img-5023/configuracion-gelgenie.json salida-img-5023-gelgenie
```

El ajuste global usa **gamma 0,65** y **contraste 0,95**. En este caso se corrió el modelo **Universal** de GelGenie en ONNX sobre la copia editada, reducida a 1280 px de ancho con remuestreo BOX. Se promediaron los tres canales RGB, se normalizó entre los percentiles 0,1 y 99,9 y se filtraron componentes menores de 12 píxeles a esa escala. El modelo de cada gel se revisa con el original antes de elegir la máscara. Aquí las seis bandas principales quedaron con contornos continuos. Para medir, la máscara se volvió a llevar al tamaño del recorte por vecino más cercano y se aplicó sobre los píxeles del original.

La señal neta de las tablas es la suma del promedio RGB dentro de cada máscara menos el promedio del fondo local por el área de la máscara. El fondo se tomó en una corona de 6 a 15 píxeles del recorte, excluyendo otras regiones segmentadas. Para detectar recorte se revisaron los canales RGB de la banda. El criterio conservador del caso marcó píxeles de **254 o 255** en la imagen de 8 bits.

## Calibración y resultados

Se cargaron **3 µL de muestra por carril** y **3 µL de marcador de 100 pb a 25 ng/µL**, equivalentes a **75 ng totales de marcador**. La ficha informa masas para una carga de 500 ng. Por eso la banda conjunta de 500/517 pb se escaló de 97 a **14,55 ng** y la de 600 pb se escaló de 18 a **2,70 ng**. La regresión con 12 bandas del marcador dio **R² = 0,863** y un **error relativo mediano del 20 %** al retirar una referencia por vez y predecir su masa.

| Banda principal | Referencia más cercana | Señal registrada respecto a la referencia | Evaluación |
| --- | --- | ---: | --- |
| M1 | 500/517 pb | 2,34× | Saturada |
| M2 | 600 pb | 20,92× | Saturada |
| M3 | 500/517 pb | 3,04× | Saturada |
| M4 | 600 pb | 14,38× | Sobre el intervalo calibrado |
| M5 | 500/517 pb | 2,81× | Saturada |
| M6 | 600 pb | 16,54× | Sobre el intervalo calibrado |

El ejemplo de bandas principales se entrega sin valores fiables de concentración. El CSV conserva las extrapolaciones exploratorias de M4 y M6 en una columna identificada. Como ejemplo separado de una **banda secundaria solicitada**, la banda superior de M6 sí quedó dentro del intervalo, con **5,91 ng estimados** y **1,97 ng/µL** tras dividir por 3 µL. Esa banda está fuera de la máscara principal de la figura.

[Tabla de bandas principales](cuantificacion-principales.csv) · [Calibración del marcador](calibracion-100-pb.csv) · [Buenas prácticas](../../references/cuantificacion-gelgenie.md)
