# evolutiva

Material de CC521. La última presentación y el sustento que pidió el profesor están en este repositorio.

## Estudio

Mapa de las tres prácticas, con los papers y el código de cada una: `estudio/referencias.md`. Los prompts de audio, video y cuestionario para NotebookLM están en `estudio/notebooklm.md`.

## Calificada 5

Exposición del reporte técnico. Para preparar las preguntas de después, leer `calificada5/estudio_y_preguntas.md`. El guion está en `calificada5/dialogo (2).md`, las diapositivas en `calificada5/expo_reporte (1).pdf` y las cifras en `calificada5/reporte_tecnico.pdf`.

## Qué leer, y en qué orden

1. `presentacion_2.pdf` — la exposición del cruzamiento por permutación (PMX y SX) sobre el genético de Mpourdakos (2025).
2. `calificada3/sustento_convergencia.md` — de dónde sale que ese proceso converge, con la página exacta y un texto de un minuto para decirlo.
3. `calificada3/Mpourdakos_2025_A_Comparison_Between_Metaheuristics_in_Production_Scheduling_Optimization.pdf` — la tesis. No trae esta prueba.

## La respuesta, en una frase

El sustento está en Goldberg y Lingle (1985), *Proceedings of the First International Conference on Genetic Algorithms*, páginas 154–159. La fórmula está en la **página 157**. La tesis no cita ese proceeding.

Ese artículo ya figuraba en las referencias de la presentación. La diapositiva «¿Por qué funciona?» repetía la conclusión y no mostraba la cuenta.

## Qué se puede afirmar

- Un o-esquema es un patrón de pocas órdenes fijas en puestos concretos. En la página 157, la probabilidad de que sobreviva al PMX es

  \[
  P(S) = \frac{k - \delta + 1}{\ell} + \frac{\ell - k - \delta + 1}{\ell}\left(1 - \frac{k+1}{\ell}\right)
  \]

  Con longitud 10 y un tramo de 3, un patrón de una posición sobrevive cerca de 0,88 y uno más largo cerca de 0,56. La ruleta copia más las listas buenas, así que esos bloques se concentran.
- En el mismo artículo, con ruleta y PMX, una corrida del viajante de 10 ciudades llega al óptimo (costo 378) y la otra a 381. La figura 3 es la curva del mejor.
- El operador que corre la tesis es el SX: los mismos swaps, y se detiene en el primero que mejora. Conserva más del padre de partida. La fórmula escrita es la del PMX.
- En el código se guardan los 28 mejores. El mejor \(C_{\max}\) no sube, así que la curva se aplana.

## Qué no se afirma

El makespan final no queda certificado como el mínimo del HFFS. La mutación solo acepta un swap vecino si mejora, y la tesis (sección IV.1.5) advierte que el genético puede estancarse en un óptimo local.

El texto para decirlo en voz está al final de `calificada3/sustento_convergencia.md`.
