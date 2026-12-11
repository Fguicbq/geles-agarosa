# Ajuste tonal para presentación

El ajuste es opcional. Conserva el JPG y el recorte limpio. Aplica una misma curva a cada canal RGB y a todos los píxeles del recorte, incluidos marcador, muestras y fondo. Las zonas solo sirven para comparar curvas. La figura pone el panel sin ajuste arriba y «Imagen editada» abajo, con la misma escala y los mismos rótulos. [Guía de integridad de imagen de Nature](https://research-figure-guide.nature.com/figures/image-integrity/)

## Elegir un ajuste basado en una banda tenue

Revisa `recorte.png` a resolución nativa. En un mismo carril, marca un rectángulo sobre un trazo débil que ya pueda localizarse y otro rectángulo vecino con fondo comparable. Evita el pozo, el borde del gel, las bandas adyacentes y las zonas saturadas. Puedes repetirlo en otros carriles y el marcador. Si solo se aprecia ruido difuso, mantén el recorte original.

Añade `ajuste_visual` al JSON que ya usaste para rotular. Las coordenadas son `[izquierda, arriba, derecha, abajo]`, en píxeles del recorte final. Los siguientes rectángulos ilustran el formato y deben adaptarse a cada toma.

```json
"ajuste_visual": {
  "modo": "auto",
  "zonas": [
    {"banda": [1345, 707, 1465, 728], "fondo": [1345, 750, 1465, 771]}
  ]
}
```

Vuelve a ejecutar el script hacia una carpeta de salida nueva. El modo automático compara las medianas de luma de banda y fondo antes y después. Prueba primero los cambios más pequeños. Acepta una curva si, en todas las zonas, la diferencia aumenta al menos 2 niveles y un 12 %, la mediana del fondo sube como máximo 16 niveles y su intervalo P10–P90 aumenta como máximo 2 niveles o un 50 %, lo que sea mayor. Una zona débil que no se distingue de su fondo en el original detiene la selección. Estos umbrales son criterios prácticos de visualización en una escala de 8 bits.

Si ninguna curva supera el criterio, obtendrás el recorte rotulado y el motivo en `ajuste-visual.json`. Revisa el original y la elección de fondo antes de decidir si sirve una edición de presentación.

## Repetir el aspecto de IMG_5280

El modo manual permite repetir una curva documentada sin buscar automáticamente otra. En IMG_5280, `gamma: 0.784` aproxima el brillo de la referencia y `contraste: 0.98` comprime suavemente las luces. Úsalo para una comparación de presentación y revisa en ambos paneles que siguen visibles el marcador, el fondo y las bandas débiles.

```json
"ajuste_visual": {"modo": "manual", "gamma": 0.784, "contraste": 0.98}
```

La curva es `salida = redondear(255 × contraste × (entrada / 255)^gamma)`. Un gamma menor que 1 levanta sombras y medios tonos. El factor de contraste comprime el rango de salida. Cuando se aplica el ajuste, `recorte-editado.png` contiene la copia sin rótulos y `comparacion.png` muestra ambos paneles alineados. `ajuste-visual.json` registra los parámetros y, en modo automático, las zonas evaluadas y sus cambios de luma.

La edición puede hacer más visible una señal existente. Para identificar una banda, vuelve al recorte original y, cuando sea posible, a otra exposición. Los valores de luma ayudan a elegir una presentación y la cuantificación queda fuera de este flujo.
