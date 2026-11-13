# Prompts para NotebookLM

Sube solo el PDF `estudio_replica_y_exposicion.pdf`. No subas el cuaderno anterior ni las diapositivas viejas de la carpeta padre. Los tres prompts usan ese PDF como única fuente. Si el audio, el video o el quiz dicen un número que no está ahí, está mal.

Lo que el PDF deja cerrado, y hay que repetir igual:

- Tesis, 50 órdenes por 6 etapas: genético 544,66, ALNS 604,11. El mejor es el genético, con el mismo tiempo de cómputo. Es 1 de las 8 filas a su favor. La excepción publicada es 10 por 9.
- Semilla 2025, la planta que se corre: 8 órdenes, 3 etapas, máquinas 2, 3 y 2. Los dos métodos terminan en 83. La búsqueda dura cerca de 0,11 s y 0,26 s.
- Ese 83 ya es el menor makespan de las 40.320 listas. Lo alcanzan 332, y 2 ya estaban en la población inicial. Por eso aquí la calidad se empata.
- En la generación 1 no hay mutación, porque \(u = 0{,}964\). La primera mutación real es la generación 5: de 90 a 89. La ALNS, en la iteración 3, propone 95 y se rechaza.
- Las cifras 69 y 65, y la bajada de 73 a 69, no están en esta réplica. No se usan.
- La última diapositiva se titula «Resultado de la comparación». No se llama cierre y no termina en un agradecimiento.

---

## 1. Audio de estudio

Copia este prompt en NotebookLM al pedir la guía de audio.

```text
Eres un profesor de computación evolutiva preparando a un estudiante para exponer, en español, una réplica de la tesis de Ilias Mpourdakos (2025). Usa únicamente el PDF de estudio que tienes cargado. No inventes cifras. No digas que el makespan baja de 69 a 65 ni de 73 a 69.

Quiero un audio de estudio, hablado con calma, de unos 20 a 25 minutos, como si el estudiante lo escuchara la noche anterior a la exposición. Estructura:

1. En dos minutos, el problema: planta por etapas, varias máquinas por etapa, órdenes de cliente, viaje entre máquinas, buffers, y el objetivo de minimizar el makespan.
2. Por qué no se calcula el horario perfecto con buffers en cada lista: el problema es NP-difícil. Con 8 órdenes sí se pueden revisar las 40320 listas bajo least-load, y el menor makespan de esa revisión es 83, en 332 listas.
3. Qué comparó la tesis: algoritmo genético contra ALNS, mismo tiempo de computadora. El genético gana en 8 de 9 tamaños. El caso para citar es 50 órdenes por 6 etapas: 544,66 frente a 604,11. Di que el gráfico de porcentajes marca esa fila en verde y deja en ámbar la única fila negativa, 10 por 9. Las filas no se comparan entre sí.
4. Qué se replica y qué no. Se replica el genético con población 30, 100 generaciones, probabilidad de mutación 0,3, ruleta, cruce SX y elitismo de 28. La semilla 2025 es la de la demostración; la tesis no la publica. No se replican las 27 plantas. La ALNS sí se corre en esta misma planta: arranca en la lista de 83, hace 400 iteraciones y se queda en 83. En la iteración 3 aparece una lista de 95 y se rechaza. El solver de pago IBM CPLEX se sustituye por OR-Tools.
5. La muestra: 3 etapas, máquinas 2, 3 y 2, 8 órdenes, 16 trabajos. Mejor inicial 83, en dos listas. Peor 101. Media 92,2. Describe el gráfico de barras de esa población: verde en las dos de 83 y una línea en la media.
6. La primera generación, despacio: giros 0,244 y 0,674; padres con makespan 89 y 87; cruce SX que deja hijos en 87 y 89; u igual a 0,964, así que no hay mutación. Reemplazo: salen 99 y 101. El mejor sigue en 83 y la media baja a 91,4.
7. La primera mutación real, en la generación 5: u igual a 0,215, posición 0, un intercambio a la derecha que baja un candidato de 90 a 89.
8. Las 100 generaciones: el mejor sigue en 83. La media llega a 83 en la generación 40. Quedan 6 listas distintas, todas con makespan 83. Es el gráfico de dos curvas.
9. Cómo se aplicaría el mismo método a una planta nueva, en seis pasos.
10. El resultado, con las tres frases de la última diapositiva: 544,66 contra 604,11; empate en 83 con tiempos distintos; el mejor horario de la planta chica ya estaba en el arranque. Después, cinco preguntas que el profesor puede hacer y la respuesta en una frase cada una. No cierres con un agradecimiento ni con una invitación a preguntas.

Habla en español claro. Define cada sigla la primera vez: HFFS, AG, ALNS, SX, CP, CPLEX, OR-Tools, makespan y Cmax. No leas tablas enteras: di el patrón y un ejemplo. Al final, recuerda qué no hay que afirmar: no mezclar el 83 de esta planta con el 83,88 de la fila 10 por 3.
```

---

## 2. Video

```text
Con el PDF de estudio como única fuente, prepara el guion de un video de 8 a 10 minutos para acompañar la exposición. El video no sustituye las diapositivas: muestra el mecanismo de la primera generación y la primera mutación real.

Formato de salida:
- Título del video.
- Lista de escenas. Para cada escena: segundo de inicio aproximado, qué se ve en pantalla, texto en cámara si hace falta, y narración literal en español.
- No más de 12 escenas.

Orden obligatorio de las escenas:
1. El problema en una frase y el objetivo Cmax.
2. Una planta dibujada: 3 etapas, 2, 3 y 2 máquinas, 8 órdenes y 16 trabajos.
3. Un cromosoma como lista de 8 números y la regla least-load en una oración.
4. La población inicial: mejor 83, peor 101, media 92,2.
5. La ruleta elige al cromosoma 7 (89) y al 20 (87). Di que las probabilidades están entre 3,0 % y 3,7 %.
6. El cruce SX: un hijo baja de 89 a 87; el otro sale de 87 y termina en 89.
7. La generación 1 no muta, porque u = 0,964. Dilo con claridad.
8. La mutación de la generación 5: posición 0, solo a la derecha, de 90 a 89.
9. La curva de 100 generaciones: el mejor quieto en 83 y la media que llega a 83 en la generación 40.
10. Resultado de la comparación, que es el título de la última diapositiva. En la tesis el caso claro es 50 por 6, 544,66 contra 604,11, a igual tiempo. En la semilla 2025 la calidad se empata en 83 y el tiempo no: cerca de 0,11 segundos el genético y cerca de 0,26 la ALNS. Di por qué: el mejor horario ya estaba en el arranque, y las paradas no son el mismo reloj. En pantalla, la figura de cinco barras, con la de 95 rechazada. No pongas un rótulo de cierre ni una línea de agradecimiento.

Prohibido: citar 69 a 65, o decir que el campeón de esta muestra baja de 73 a 69. Si un número no está en el PDF, no lo uses.
```

---

## 3. Quiz

```text
Genera un quiz de 20 preguntas en español, solo con el PDF de estudio, para que el estudiante se prepare ante el profesor. Mezcla cuatro tipos:

- 8 preguntas de concepto (HFFS, makespan, least-load, buffer, ruleta, SX, mutación, elitismo).
- 6 preguntas de la corrida semilla 2025, con el número exacto (83, 101, 92,2, 0,964, 89 a 87, generación 5, 90 a 89, 16 trabajos, máquinas 2-3-2, iteración 3 con 95, 40320 listas, 332 listas en 83).
- 4 preguntas de la tesis (8 de 9, la excepción 10 por 9, parámetros 30 y 100 y 0,3, y el caso 50 por 6 con 544,66 frente a 604,11).
- 2 preguntas trampa. Una: que el 83 de la muestra y el 83,88 de la fila 10 por 3 son el mismo resultado. Otra: que esta réplica usó CPLEX, que la primera generación sí mutó, o que en la semilla 2025 la ALNS bajó de 83.

Para cada pregunta entrega:
1. La pregunta.
2. La respuesta correcta, en una o dos frases.
3. Por qué las otras salidas típicas están mal, si la pregunta es de opción múltiple. Usa 4 opciones en las de número y en las trampa.
4. La idea del PDF de la que sale la respuesta, dicha en corto, sin inventar un número de página.

Ordena de lo más fácil a lo más fácil de confundir. Al final, lista de 10 frases que el estudiante debe poder decir de memoria. Entre esas 10 tienen que estar estas tres: 544,66 contra 604,11 y el mejor es el genético; en la semilla 2025 los dos terminan en 83 y el genético tarda menos; el 83 de esta planta no es el 83,88 de la fila 10 por 3.
```
