# NotebookLM — teoría y código de las tres prácticas

Un cuaderno. Los prompts de abajo estudian la teoría y el código, y el último arma el cuestionario. No son el guion de los 20 minutos.

## Qué subir

Sube estos archivos y nada más. Si entra otro PDF, las cifras se mezclan.

1. `estudio/referencias.md` — el mapa. Dice qué cifra pertenece a qué práctica.
2. `calificada5/reporte_tecnico.pdf` — el reporte que se defiende.
3. `calificada5/estudio_y_preguntas.md` — operadores, fórmula y preguntas.
4. `calificada3/sustento_convergencia.md` — la página 157 y Rudolph, explicados.
5. `calificada3/mejora/estudio_replica_y_exposicion.md` — la réplica de la semilla 2025 y qué hace cada parte del código.

NotebookLM no ejecuta cuadernos. El código de la calificada 3 está descrito en el archivo 5. El de la calificada 5 está descrito en la sección 3.2 del reporte: es el repositorio de la tesis con PyGAD, y la aptitud no ajusta buffers.

No subas `AG_HFFS_Colab Tesis.ipynb`, ni el guion viejo que baja de 69 a 65, ni las diapositivas de la carpeta padre de `calificada3`. Esa bajada es otra corrida.

Si el cuaderno es solo la calificada 3, no uses los prompts de este archivo. Usa `calificada3/mejora/prompts_notebooklm.md` y sube solo `estudio_replica_y_exposicion.pdf`.

---

## Audio

Pega esto al pedir la guía de audio.

```text
Eres un profesor de computación evolutiva. Hablas en español, con calma, para un estudiante que va a defender tres prácticas hechas sobre la misma tesis. El audio dura entre 25 y 30 minutos. Es una clase de repaso, no el discurso de la exposición.

Usa únicamente los archivos cargados. Si una cifra no está en el archivo de su práctica, no la digas. Cada práctica tiene sus propios números y no se intercambian.

Regla de cifras, dila una vez al principio y respétala:
- Presentación del operador: Goldberg y Lingle, 1985, páginas 155 y 157. Con longitud 10 y tramo 3, un patrón de longitud 0 sobrevive con probabilidad 0,88 y uno de longitud 2 con 0,56. En el viajante, una corrida llega a costo 378 y la otra a 381.
- Calificada 3, semilla 2025: 8 órdenes, 3 etapas, máquinas 2, 3 y 2. Genético y ALNS terminan en 83. Tiempos cerca de 0,11 s y 0,26 s. En la tesis, la fila para citar es 50 pedidos por 6 etapas: 544,66 frente a 604,11. En la generación 1 no hay mutación porque u es 0,964. La primera mutación real es la generación 5, de 90 a 89.
- Calificada 5: óptimo exacto 66, solo 315 permutaciones de 3 628 800. Treinta corridas. A la generación 100, el 57 por ciento está en 66, que son 17 de 30, con error estándar de 9 puntos, y el 87 por ciento queda a una unidad. En la tabla de tres corridas el mejor de 3 por 10 es 67, hallado en la generación 64. El 500 de 3 por 30 no baja porque una sola máquina suma 493.
- Prohibido: decir que el makespan baja de 69 a 65. Esa corrida no está en las fuentes de este cuaderno.

Estructura:

1. Tres minutos. Qué problema resuelve la tesis de Mpourdakos, 2025: flow-shop híbrido flexible, pedidos que son lotes, transporte, buffers, objetivo makespan. Por qué el factorial obliga a una metaheurística: 10 factorial es 3 628 800, 30 factorial tiene 33 cifras, 50 factorial tiene 65.

2. Siete minutos de teoría, despacio. Primero, por qué el cruce de un punto de Holland no vale: con los padres de la página 155 y un corte tras el tercer gen, el hijo repite 7 y 1 y pierde 4 y 9. Segundo, el PMX: las parejas 5 con 2, 6 con 3 y 7 con 10, y por qué un intercambio siempre deja una permutación. Tercero, el o-esquema ! ! 5 ! 1 ! ! !, longitud de definición 2, y la fórmula de la página 157. Calcula en voz el 0,88 y el 0,56. Cuarto, Rudolph, 1994: guardar al mejor no basta; la mutación tiene que poder llegar de cualquier permutación a cualquier otra. Quinto, el elitismo de esta implementación: se quedan 28 de 30, así que el mejor makespan no sube. Sexto, la estimación de Montecarlo, Ross, capítulo 8: p gorro es la fracción de corridas a distancia épsilon del óptimo, y el error estándar es la raíz de p por 1 menos p, sobre R. Con 0,57 y 30 corridas, di que sale cerca de 0,09.

3. Seis minutos del código de la calificada 3, el archivo de la réplica. Cromosoma igual a permutación de órdenes. Población 30, 100 generaciones, probabilidad de mutación 0,3, ruleta, cruce SX, elitismo de 28, fitness 1 entre Cmax. La decodificación es least-load y después un modelo de intervalos. El repositorio de la tesis resuelve los buffers con CPLEX; esta réplica usa OR-Tools. La mutación del repositorio usa k menos i en las dos ramas; esta réplica sí mira a la izquierda y a la derecha. La semilla 2025 no la publica la tesis. Cierra con la generación 1 y con la mutación de la generación 5, con los números de arriba.

4. Seis minutos del código de la calificada 5. Es el código público de la tesis, en PyGAD. El único cambio es que la aptitud usa el makespan de la máquina de menor carga, sin buffers. Di los dos detalles que el reporte encontró en ese código: la mutación solo mira a la izquierda, y la probabilidad efectiva es 0,5 porque PyGAD no aplica la probabilidad de mutación a una mutación escrita por el usuario. Luego el experimento: enumerar las 3 628 800 permutaciones, óptimo 66, y las 30 corridas. Separa el 66 de las 30 corridas y el 67 de la tabla de tres corridas. Explica el 500.

5. Tres minutos de cierre. Qué se puede afirmar: los bloques cortos sobreviven al PMX, el mejor no empeora por el elitismo, y la proporción de corridas en el óptimo crece con las generaciones. Qué no se afirma: que el makespan final sea el mínimo global del HFFS, porque Local Swap no cumple la condición de Rudolph. Cinco preguntas, y la respuesta en una frase: qué es un o-esquema, dónde está la fórmula, por qué el cruce de un punto falla, por qué 66 y 67 no son la misma cifra, y por qué la mutación del reporte no es la de la réplica con OR-Tools.

Define cada sigla la primera vez: HFFS, makespan, Cmax, PMX, SX, ALNS, CPLEX, OR-Tools, PyGAD. No leas tablas enteras. No cierres con un agradecimiento.
```

---

## Video

Pega esto al pedir el video.

```text
Con los archivos cargados como única fuente, escribe el guion de un video de estudio de 12 minutos, en español. El video enseña el mecanismo y el código. No es un resumen de diapositivas ni una despedida.

Formato:
- Título.
- Como máximo 14 escenas. Para cada una: segundo de inicio, qué se ve, y la narración literal.
- En pantalla, una sola cifra por escena, y el nombre de la práctica a la que pertenece.

Orden:

1. El problema en una frase: ordenar pedidos en un flow-shop híbrido flexible para minimizar el makespan.
2. El factorial: 10 pedidos son 3 628 800 órdenes. Con 30 o 50 no se enumeran.
3. El cruce de un punto rompe la permutación. Muestra los padres de Goldberg y Lingle y el hijo con 7 y 1 repetidos.
4. El PMX repara con intercambios. Muestra las parejas 5-2, 6-3 y 7-10 y los dos hijos correctos. El segundo termina en 4 3.
5. Un o-esquema en una línea: ! ! 5 ! 1 ! ! !, delta igual a 2. Escribe la fórmula de la página 157 y los dos resultados, 0,88 y 0,56, con longitud 10 y tramo 3. Rotula la escena como presentación del operador, Goldberg y Lingle, 1985.
6. Elitismo: de 30 individuos se quedan 28. El mejor makespan no sube. Dibuja una escalera. Si el eje es 1 entre Cmax, los escalones suben; el makespan baja.
7. Rudolph en una frase: hace falta una mutación que alcance cualquier permutación. Local Swap solo acepta el intercambio si mejora.
8. Código de la calificada 3. En pantalla, cinco líneas de parámetros: población 30, mutación 0,3, 100 generaciones, 8 órdenes, semilla 2025. Narra que los buffers van con OR-Tools y que esta réplica sí mira vecinos a la derecha.
9. Resultado de esa semilla, y solo de esa: los dos métodos en 83; 0,11 segundos y 0,26 segundos. La fila de la tesis, en otro recuadro: 544,66 contra 604,11, 50 por 6.
10. Generación 1 de esa semilla: no hay mutación porque u es 0,964. La mutación real llega en la generación 5, de 90 a 89.
11. Código de la calificada 5, en otro color de rótulo. PyGAD, aptitud sin buffers, mutación que solo mira a la izquierda, probabilidad efectiva 0,5.
12. El óptimo exacto de 3 etapas y 10 pedidos: 66, en 315 listas. Treinta corridas. A la generación 100, 57 por ciento en 66 y 87 por ciento a una unidad.
13. La tabla de tres corridas es otro experimento: en 3 por 10 el mejor es 67, en la generación 64. En 3 por 30 el valor 500 no se mueve porque una máquina suma 493.
14. Cierre de estudio, dos frases: los bloques cortos sobreviven al PMX, y la proporción de corridas en el óptimo se estima como en Montecarlo. No hay rótulo de gracias.

Prohibido mostrar 69 y 65. Prohibido poner el 83 y el 66 en la misma escena. Prohibido decir que la réplica con OR-Tools y el reporte con PyGAD son la misma ejecución.
```

---

## Cuestionario

Pega esto al pedir el cuestionario, en el mismo cuaderno.

```text
Genera un cuestionario de 24 preguntas en español, solo con los archivos cargados, para preparar la defensa de las tres prácticas. Es un examen oral corto: la respuesta correcta cabe en una o dos frases.

Usa únicamente cifras que estén en las fuentes. Cada pregunta declara a qué práctica pertenece. No mezcles el 83 de la semilla 2025 con el 66 ni con el 67 de la calificada 5. No uses la bajada de 69 a 65: esa corrida no está en las fuentes.

Reparte las 24 así:

- 6 de teoría del operador. O-esquema, longitud de definición, fórmula de la página 157, por qué el cruce de un punto produce repetidos, qué parejas arma el PMX con los padres de Goldberg y Lingle, y la diferencia entre PMX y SX. Incluye el cálculo: con longitud 10 y tramo 3, delta 0 da 0,88 y delta 2 da 0,56.
- 4 de convergencia. Elitismo y por qué el mejor makespan no sube. Qué exige Rudolph para el óptimo global con probabilidad 1. Por qué Local Swap no lo cumple. Cómo se estima p gorro y el error estándar, con 0,57 y 30 corridas, cerca de 0,09. Cita a Ross, capítulo 8, en una de ellas.
- 6 de la calificada 3, con el número exacto. Semilla 2025, máquinas 2, 3 y 2, empate en 83, tiempos 0,11 s y 0,26 s, u igual a 0,964 en la generación 1, mutación de la generación 5 de 90 a 89, y la fila 50 por 6 con 544,66 frente a 604,11. Una pregunta debe preguntar qué cambió el código: buffers con OR-Tools, y la mutación sí mira a la derecha.
- 5 de la calificada 5, con el número exacto. Óptimo 66 en 315 de 3 628 800 permutaciones. 17 de 30 en el óptimo a la generación 100, error estándar de 9 puntos. 87 por ciento a una unidad. El mejor de la tabla de tres corridas en 3 por 10 es 67, en la generación 64. El 500 de 3 por 30, con una máquina que suma 493. Una pregunta debe decir que esa corrida usa PyGAD, la aptitud no ajusta buffers, la mutación solo mira a la izquierda y la probabilidad efectiva es 0,5.
- 3 preguntas trampa, de opción múltiple con 4 opciones. Una: el 83 de la semilla 2025 y el 66 del óptimo exacto son el mismo experimento. Otra: el 67 de la tabla y el 66 de las 30 corridas son el mismo resultado. Otra: la réplica con OR-Tools y el reporte con PyGAD ejecutan el mismo código, o la primera generación de la semilla 2025 sí mutó.

Para cada pregunta entrega:
1. La práctica a la que pertenece: operador, convergencia, calificada 3 o calificada 5.
2. La pregunta.
3. La respuesta correcta, en una o dos frases.
4. En las de opción múltiple, por qué cada distractor está mal.
5. De qué idea de las fuentes sale, en una línea, sin inventar un número de página que no esté en los archivos.

Ordena de la definición al número fácil de confundir. Al final, escribe 8 frases para decir de memoria. Tienen que estar estas cuatro: la fórmula de supervivencia está en Goldberg y Lingle, 1985, página 157; en la semilla 2025 los dos métodos terminan en 83 y el genético tarda menos; en la calificada 5 el 66 es el óptimo de las 30 corridas y el 67 es el mejor de la tabla de tres; Local Swap no cumple la condición de Rudolph, así que no se afirma el óptimo global.
```
