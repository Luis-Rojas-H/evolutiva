# Guion de la persona 2

Método de solución. Diapositivas 8 a 13 de la presentación fija. El texto de las diapositivas no se cambia: este guion es lo que se dice encima.

La tesis es Ilias Mpourdakos (2025), *A Comparison Between Metaheuristics in Production Scheduling Optimization*, dirigida por Ioannis Mourtos. Lo que se explica aquí está en las secciones III.3 y IV.1, y los parámetros en la sección V.2.

Seis diapositivas. Cada una cabe en poco más de un minuto.

---

## 8. Decodificación: de la permutación al programa

El cromosoma no es el horario. Es solo el orden en que se lanzan los pedidos. Las máquinas y las horas las calcula un decodificador, en dos fases.

**Fase 1, menor carga.** Se recorren los pedidos en el orden de la permutación. Dentro de cada pedido van sus trabajos. En cada etapa que el trabajo sí visita, se elige una máquina. La tesis llama a esta regla least-load: la máquina en la que ese trabajo puede empezar antes.

En la diapositiva, \(EST(m)\) es ese instante. Es el máximo entre dos relojes: \(L_m\), que es cuándo se libera la máquina, y el fin del trabajo en la etapa anterior más el transporte hasta \(m\). Se elige la máquina con el menor \(EST\). Al terminar esta fase ya están la asignación y la secuencia de cada máquina. Todavía no se han usado los buffers.

El tiempo de proceso es \(p_{sj}\): depende del trabajo y de la etapa. Las máquinas de una misma etapa son idénticas, así que ese tiempo no cambia según cuál de ellas lo haga.

**Fase 2, modelo CP.** Un modelo de programación con restricciones toma esas secuencias y mueve los inicios y los fines para que los buffers de entrada y de salida no pasen de su capacidad. No cambia la máquina ni el orden. Si el buffer de salida está lleno, la operación puede durar más que su tiempo de proceso, porque la pieza se queda en la máquina. El resultado es un programa factible y su makespan.

La sección III.3 remite el detalle de esta fase al artículo de Vatikiotis y otros (2024). En la diapositiva aparece el límite de 10 segundos. Al decirlo, se presenta como el tope de cómputo de esa fase, no como un resultado de calidad.

---

## 9. Ejemplo: la permutación determina el makespan

Este dibujo es nuestro. No es una figura de la tesis. Hay 3 etapas: dos máquinas, una máquina y dos máquinas. Hay 3 pedidos. El pedido 1 trae los trabajos 1 y 2. El pedido 2 trae el trabajo 3, que se salta la etapa 2. El pedido 3 trae el trabajo 4.

Es la misma planta con dos órdenes. Con \((O_2, O_1, O_3)\) el makespan es 19. Con \((O_3, O_1, O_2)\) baja a 17. Los huecos en blanco son viaje o espera, no proceso.

La frase para cerrar la diapositiva: el orden de entrada cambia el makespan, y por eso vale la pena buscar. El genético propone permutaciones y se queda con la mejor que evaluó. Con 3 pedidos se podrían mirar las 6 listas; con 10 ya son 3,6 millones, y con 50 el factorial tiene 65 cifras. Por eso el método no recorre el factorial.

---

## 10. Función de evaluación

Lo que sale del decodificador es el makespan del programa. Menor es mejor.

El ALNS usa ese número como costo: \(c = C_{\max}\). El genético necesita una nota que suba cuando el horario mejora, porque la ruleta premia notas altas. Por eso el fitness es el inverso: \(f = 1/C_{\max}\).

Los números de la derecha son la familia 10 pedidos por 3 etapas, Tablas III y V. Son promedios de esa familia, no el makespan de un solo cromosoma. En el genético el promedio publicado es 83,88 y el fitness publicado es 0,01192, que es \(1/83{,}88\). En el ALNS el promedio es 87,89. El 0,01138 de al lado es solo el inverso de ese promedio, para ver la misma escala: menor makespan, mayor fitness. El ALNS no guarda ese fitness. Compara makespan.

Cada evaluación es decodificar la lista y resolver el modelo CP. Por eso una corrida de la tesis tarda minutos: son 30 listas, 100 generaciones, y el cruce vuelve a evaluar después de cada intercambio.

Si preguntan qué pasa cuando el CP no encuentra un horario factible: en el guion del grupo el makespan se toma como infinito y el fitness como cero. La tesis no escribe esa penalización en el texto.

---

## 11. Flujo del algoritmo genético

Se señala el diagrama y después el pseudocódigo.

Primero se crean 30 permutaciones al azar. Cada una es un orden de lanzamiento de los pedidos. No se mete un horario construido a mano. Cada permutación se decodifica y se evalúa con \(f = 1/C_{\max}\).

Luego se repite 100 veces. En cada generación:

1. **Ruleta.** Salen dos padres. La probabilidad de la lista \(i\) es su fitness dividido por la suma de los fitness de las 30. Los mejores tienen más chance, y el azar sigue entrando. Si los makespan son parecidos, las probabilidades también lo son.
2. **Cruce SX.** De esos dos padres salen dos hijos.
3. **Mutación.** Con probabilidad 0,3 se muta un hijo. Esa probabilidad se sortea una sola vez. En el pseudocódigo el chequeo aparece en el flujo y otra vez dentro del Local Swap; al hablar se cuenta un solo sorteo. Si se aplicaran los dos, la probabilidad real sería \(0{,}09\).
4. **Reemplazo.** Se evalúan los hijos. La nueva población son las 28 mejores listas de la anterior más los dos hijos.

La tesis, en la sección V.2, publica tres parámetros: población 30, 100 generaciones y probabilidad de mutación 0,3. Salieron de un diseño factorial preliminar. El 28 no está escrito en la tesis. Es la regla del código con el que se corrió PyGAD: se conservan \(N - 2\) listas y entran los dos hijos. Con esa regla, el mejor de la generación no sale.

Al terminar se devuelve la mejor permutación y el programa que el decodificador construye con ella. Es lo mejor hallado en esas 100 generaciones, no un óptimo demostrado.

El ajuste fino con TPE, el de la sección V.6, es posterior. Esta diapositiva es la comparación, con 30, 100 y 0,3 fijos.

---

## 12. Cruce: Swap Crossover (SX)

El cruce es el Swap Crossover de Guan y otros (2023). La tesis lo eligió para el resto de experimentos porque queda entre la calidad del cruce más lento y la velocidad del cruce más rápido. Esa comparación de cruces la cuenta la persona 3. Aquí se explica cómo opera.

El hijo empieza como copia del padre 1. Se recorre cada posición. Si el pedido de esa posición ya es el del padre 2, se sigue. Si no, se busca en el hijo dónde está el pedido que el padre 2 tiene ahí, y se intercambian. Después de cada intercambio se evalúa. Si el fitness ya supera al del padre 1, se devuelve ese hijo y no se sigue. Así el hijo hereda de los dos padres y sigue siendo una permutación válida: cada pedido aparece una vez.

El segundo hijo se arma igual, con los padres intercambiados.

Las letras de la diapositiva son un esquema, no pedidos de la tesis. El padre 1 es \(ABCDE\). El padre 2 es \(CAEBD\).

- Paso 1. La primera posición debe ser \(C\). Se intercambian \(A\) y \(C\). Queda \(CBADE\).
- Paso 2. La segunda debe ser \(A\). Se intercambian \(B\) y \(A\). Queda \(CABDE\).
- Paso 3. La tercera debe ser \(E\). Se intercambia y queda \(CAEDB\). La diapositiva corta aquí, cuando el fitness ya superó al padre 1.

La tesis dice que el operador busca un hijo parecido al segundo padre y se detiene cuando ya es mejor que el primero. Si ningún intercambio mejora, el recorrido sigue hasta alinear el hijo con el padre 2.

---

## 13. Mutación: Local Swap (LS)

La mutación es el Local Swap del mismo trabajo de Guan. La sección IV.1.5 de la tesis dice que cambia un tramo corto del hijo mediante intercambios, para explorar listas que el cruce no puede armar. El cruce solo recombina pedidos que ya están en los padres. La mutación mueve pedidos dentro de una sola lista.

Con probabilidad \(1 - 0{,}3 = 0{,}7\) no se hace nada y el hijo sigue como lo dejó el cruce. Si el sorteo cae dentro de 0,3, se elige uno de los dos hijos al azar y una posición \(k\).

Se prueban intercambios de ese gen con los vecinos a distancia 1, 2 y 3, a la izquierda y a la derecha, siempre que la casilla exista. Solo se conserva el intercambio si el fitness sube. El intento siguiente ya ve la lista modificada. Si ninguno mejora, el hijo queda como estaba.

En la figura, \(k\) es la posición elegida dentro de \(O_4, O_1, O_6, O_3, O_2, O_5, O_8\). Es un esquema del operador, no una corrida de la tesis.

Con esto termina el método. El ALNS, el diseño de las 27 instancias y las tablas los explica la persona 3.

---

## Si preguntan en esta parte

**¿El cromosoma guarda la máquina?** No. Guarda el orden de los pedidos. La máquina y las horas salen del decodificador.

**¿Qué es least-load?** La máquina en la que el trabajo puede empezar antes, no la que tenga menos trabajos en abstracto. Se mira cuándo se libera y cuándo llega el trabajo, viaje incluido.

**¿El CP cambia el orden?** No. Mueve inicios y fines para respetar los buffers.

**¿Por qué \(1/C_{\max}\) y no el makespan?** Porque el genético maximiza el fitness. Al invertir el makespan, el horario más corto recibe la nota más alta y la ruleta lo favorece.

**¿El 83,88 es nuestra corrida?** No. Es el promedio de la tesis para 10 pedidos y 3 etapas. El 87,89 es el ALNS en esa misma fila.

**¿Por qué 30, 100 y 0,3?** Son los de la sección V.2, después del diseño factorial preliminar. El ajuste con TPE es otro experimento.

**¿Por qué 28?** Porque entran 2 hijos y la población sigue siendo 30. Es la regla del código. La tesis publica el 30, no el 28.

**¿El segundo hijo puede salir peor que su padre?** Sí. SX se detiene solo si mejora. Si ningún intercambio mejora, devuelve el hijo ya transformado, y ese hijo puede ser peor.

**¿La mutación está siempre?** No. Con probabilidad 0,7 no entra. Cuando entra, solo se queda el intercambio que sube el fitness.
