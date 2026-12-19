# Diálogo de la exposición del reporte técnico

**Algoritmo genético con representación por permutación para minimizar el makespan en un flow-shop híbrido flexible**

Duración aproximada de 20 minutos, unos 6 a 7,5 minutos por persona.

---

## Persona 1 (≈ 6 min)

### Presentación y resumen

Buenos días, profesor. Somos Edy Serrano, Germain Choquechambi y Luis Rojas, de la Facultad de Ciencias. Vamos a presentar nuestro reporte técnico, titulado "Algoritmo genético con representación por permutación para minimizar el makespan en un flow-shop híbrido flexible".

En pocas palabras, el trabajo replica el algoritmo genético de la tesis de Mpourdakos, del año 2025. En esa tesis cada solución es un orden de pedidos, es decir, una permutación. Nosotros explicamos cómo se representa la solución, qué operadores la transforman y por qué el algoritmo converge. Además lo ejecutamos y medimos su convergencia en probabilidad, comparándolo con el óptimo exacto de una instancia pequeña.

Yo voy a presentar la introducción y la descripción del problema. Luego mi compañero explicará la representación y los operadores, y por último mi otro compañero presentará la convergencia, los resultados y las conclusiones.

### 1. Introducción

Empecemos por el contexto. En una planta de manufactura cada pedido pasa por varias etapas, por ejemplo corte, ensamblaje y pintura, y en cada etapa puede haber varias máquinas iguales trabajando en paralelo. El orden en que se atienden los pedidos cambia el tiempo total de producción. Este problema de programación de la producción es NP-difícil. Por eso los métodos exactos solo resuelven instancias pequeñas y en la práctica se usan metaheurísticas, como señalan Naderi y sus coautores en 2014.

Entre esas metaheurísticas, los algoritmos genéticos de Holland son de los más usados en este tipo de problemas. Pero hay una dificultad. Cuando la solución es un orden, el cromosoma natural es una permutación, y el cruzamiento clásico de un punto, que fue pensado para cadenas binarias, produce hijos con elementos repetidos y otros que faltan. Para resolver eso, Goldberg y Lingle propusieron en 1985 el cruzamiento parcialmente mapeado, conocido como PMX, y además extendieron la teoría de esquemas de Holland a las permutaciones con lo que llamaron o-esquemas.

Sobre otras aplicaciones, el PMX se propuso originalmente para el problema del viajante. Después, los algoritmos genéticos con permutaciones se aplicaron a flow-shops híbridos con tiempos de preparación, en el trabajo de Sioud y coautores de 2013, y a flow-shops híbridos en manufactura colaborativa, en el trabajo de Guan y coautores de 2023.

En cuanto a resultados a favor y en contra, en lo teórico la teoría de esquemas explica por qué un algoritmo genético progresa, pero Rudolph demostró en 1994 que el algoritmo genético canónico no garantiza llegar al óptimo global si no conserva al mejor individuo. En lo empírico, la tesis encontró que el algoritmo genético da mejores soluciones que una búsqueda adaptativa de vecindario grande, conocida como ALNS, y que la ventaja crece con el tamaño del problema. En contra, el algoritmo genético tarda mucho más.

¿Por qué importa esto? En la planta de motores que estudia la tesis, reducir el makespan significa entregar antes los pedidos, liberar las máquinas y reducir el inventario en proceso.

Con todo esto, en este proyecto se desarrolló una réplica del algoritmo genético de la tesis como una solución alternativa a la búsqueda exhaustiva, utilizándose una representación por permutación de pedidos, el cruzamiento SX, la mutación Local Swap, la selección por ruleta y el elitismo, implementados en Python con la biblioteca PyGAD.

Nos planteamos tres objetivos. Primero, explicar la representación y los operadores con sus variantes. Segundo, presentar el sustento teórico de la convergencia. Y tercero, medir empíricamente la convergencia en probabilidad.

### 2. Descripción del problema

Ahora veamos el problema con más detalle. Es un flow-shop híbrido flexible. Hay un conjunto de etapas que todos los trabajos recorren en el mismo orden, sin regresar, aunque un trabajo puede saltarse alguna etapa. En cada etapa hay varias máquinas idénticas en paralelo. Los pedidos son lotes de trabajos que se programan juntos. El tiempo de proceso depende de la etapa y del trabajo. Hay tiempos de transporte entre una máquina y la de la siguiente etapa, que dependen de la distancia. Y cada máquina tiene buffers de capacidad limitada, donde los trabajos esperan si la siguiente máquina está ocupada. La figura 1 del informe muestra este esquema.

El objetivo es minimizar el makespan, que escribimos como C máximo. Es el instante en que termina el último trabajo. Queremos que ese último trabajo termine lo antes posible.

Usamos las 27 instancias de la tesis, que combinan 3, 6 o 9 etapas con 10, 30 o 50 pedidos, con tres variantes de cada combinación.

¿Y por qué es difícil? Si solo decidimos el orden de entrada de los pedidos, con 10 pedidos hay 10 factorial órdenes posibles, que son más de 3 millones 600 mil. Con 30 pedidos es un número de 33 cifras, y con 50 pedidos uno de 65 cifras. Con 10 pedidos todavía se pueden revisar todos, y de hecho lo hicimos, como verán en los resultados. Pero con 30 o 50 es imposible, y por eso se justifica usar un algoritmo genético.

Ahora mi compañero les explicará cómo se representa la solución y cómo la transforman los operadores.

---

## Persona 2 (≈ 6 min)

### 3.1 Representación de la solución

Gracias. Lo primero en un algoritmo genético es decidir cómo se representa una solución. Siguiendo a Sioud y coautores, pero con pedidos en lugar de trabajos sueltos, cada individuo es una permutación de los pedidos, o sea, el orden en que entran a la etapa 1.

A partir de ese orden se construye el programa completo, y a esto le llamamos decodificación. Los pedidos entran a la primera etapa en el orden del cromosoma, y los trabajos de cada pedido van juntos. En cada etapa, cada trabajo se asigna a la máquina de menor carga, es decir, la que puede terminarlo antes, contando el tiempo de transporte desde su máquina anterior. En la tesis, además, un modelo de programación con restricciones ajusta los tiempos para respetar los buffers.

La aptitud es uno entre C máximo. Así, un makespan menor da una aptitud mayor. Una ventaja importante es que cualquier permutación produce un programa factible, así que no hay individuos inválidos, siempre que los operadores devuelvan permutaciones.

En la figura 2 del informe se ve un cromosoma de la instancia de 3 etapas y 10 pedidos, y abajo su diagrama de Gantt. Cada fila es una máquina y cada barra es un trabajo. Por ejemplo, el pedido 48 tiene tres trabajos que se reparten entre las máquinas. Ese cromosoma da un makespan de 66, que es el óptimo de esa instancia.

### 3.2 Operadores y sus variantes

Ahora, los operadores. Empecemos por qué no sirve el cruzamiento de un punto de Holland. Ese cruzamiento corta a los dos padres en el mismo punto e intercambia las colas. Tomemos los padres del ejemplo de Goldberg y Lingle. El padre A es 9, 8, 4, 5, 6, 7, 1, 3, 2, 10, y el padre B es 8, 7, 1, 2, 3, 10, 9, 5, 4, 6. Si cortamos después de la tercera posición, el hijo queda 8, 7, 1, 5, 6, 7, 1, 3, 2, 10. Los pedidos 7 y 1 aparecen dos veces y faltan el 4 y el 9. Eso no es una permutación, y por lo tanto no representa un programa de producción.

La solución de Goldberg y Lingle es el PMX. Se eligen dos cortes, y el tramo entre ellos, que se llama sección de mapeo, define parejas de valores. Con los mismos padres, las parejas son 5 con 2, 6 con 3 y 7 con 10. Cada padre intercambia esas parejas dentro de sí mismo. Como solo se hacen intercambios, el resultado siempre es una permutación. El hijo A prima queda 9, 8, 4, 2, 3, 10, 1, 6, 5, 7. Un detalle es que el artículo original tiene una errata en el otro hijo, que en realidad termina en 4, 3 y no en 4, 6.

Existen otras variantes clásicas para permutaciones, como el cruzamiento de orden y el cíclico, que Goldberg describe en su libro de 1989. La tesis compara cuatro cruzamientos. LJMPX y MPOBX, de Sioud y coautores, dieron la mejor calidad, pero con un tiempo de cómputo hasta 35 veces mayor en promedio. PUX, que es un cruzamiento uniforme, fue el más rápido pero el peor en calidad. Y el SX, de Guan y coautores, quedó en un punto intermedio, por eso la tesis lo eligió.

¿Cómo funciona el SX? El hijo empieza como una copia del padre A, y se recorre posición por posición. Donde el hijo difiere del padre B, se hace un intercambio para que coincida con B. Después de cada intercambio se evalúa el hijo, y apenas mejora al padre A, se detiene. Igual que el PMX, solo hace intercambios, así que siempre produce permutaciones. La diferencia es que usa la función objetivo para decidir cuándo parar, o sea, es un cruzamiento guiado. Y si ningún intercambio mejora a A, el hijo termina siendo una copia de B. El algoritmo 1 del informe muestra este procedimiento.

La mutación es Local Swap, también de Guan y coautores. Se elige una posición al azar y se prueban intercambios con las posiciones a distancia 1, 2 y 3. Cada intercambio se conserva solo si mejora la aptitud, así que en el fondo es una pequeña búsqueda local. Al revisar el código encontramos dos detalles. Uno, las dos ramas del bucle restan la distancia, así que solo se prueban vecinos a la izquierda y la primera posición nunca se mueve. Y dos, PyGAD no aplica la probabilidad de mutación a una mutación definida por el usuario, así que la probabilidad real es 0,5 y no el 0,3 que dice la tesis.

Por último, la selección es por ruleta, donde cada individuo se elige con probabilidad proporcional a su aptitud. En cada generación se forma un solo par de padres, que da dos hijos. Se conservan los 28 mejores de una población de 30, y los dos hijos reemplazan a los dos peores. Todo esto corre durante 100 generaciones, como resume la tabla 1 del informe.

Con esto mi compañero va a explicar por qué este algoritmo converge y qué resultados obtuvimos.

---

## Persona 3 (≈ 7,5 min)

Las siglas se dicen por su nombre y, la primera vez, se deja la sigla entre paréntesis. Este bloque no se lee delante del profesor: es la chuleta.

| Cómo decirlo, la primera vez | Sigla | Idioma del nombre |
|---|---|---|
| o-esquema (o-schema) | o-schema | En español. El plural del artículo es *o-schemata*. |
| cruzamiento parcialmente mapeado (PMX) | PMX | En español. En inglés: *Partially Mapped Crossover*. |
| cruzamiento por intercambio (SX) | SX | En español. En inglés: *Swap Crossover*. |
| mutación de intercambio local (Local Swap) | Local Swap | En español, y se deja el nombre en inglés entre paréntesis. |
| biblioteca PyGAD (Python Genetic Algorithm) | PyGAD | Se deja el nombre de la biblioteca. |
| resolvedor CPLEX (IBM) | CPLEX | Se deja el nombre del producto. |

### 3.3 Sustento de la convergencia

Gracias. El sustento de la convergencia lo planteamos en cuatro partes. No sale de un solo teorema.

La primera es la supervivencia de bloques, y aquí el sustento no es el teorema de esquemas de Holland, porque ese teorema es para un cromosoma de ceros y unos. Nuestro individuo es una permutación: cada pedido ocupa una posición y no se repite. Goldberg y Lingle lo hacen en el artículo de 1985 Alleles, loci, and the traveling salesman problem, en español Alelos, loci y el problema del viajante, páginas 156 y 157 de las actas de la Primera Conferencia Internacional sobre Algoritmos Genéticos y sus Aplicaciones (Proceedings of the First International Conference on Genetic Algorithms and Their Applications). Ahí extienden esa teoría justamente a los órdenes. Los llaman o-esquemas (o-schemata), plantillas de orden. Un o-esquema fija algunos pedidos en ciertas posiciones y deja el resto libre. Por ejemplo, el pedido 5 en la posición 3 y el pedido 1 en la posición 5. Su longitud de definición es la distancia entre la primera y la última posición fija, que en este caso es 2. En la página 157 calculan la probabilidad de que ese bloque sobreviva al cruzamiento parcialmente mapeado (PMX, Partially Mapped Crossover), que solo intercambia posiciones y por eso siempre devuelve una permutación, igual que el cruzamiento por intercambio (SX, Swap Crossover) que usa la tesis. Con permutaciones de 10 elementos y una sección de mapeo de 3, un patrón de longitud cero sobrevive con probabilidad 0,88 y uno de longitud 2 con 0,56. Esa cuenta es la ecuación (2) de la sección 3.3 del reporte. Los bloques cortos de un buen orden pasan intactos con alta probabilidad y, si están en individuos buenos, la ruleta los multiplica. Por eso la búsqueda sobre permutaciones progresa: el cruce conserva los trozos de orden que ya funcionan.

La segunda parte es la monotonía por elitismo. Como el mejor individuo siempre está entre los 28 que se conservan, el mejor makespan de una generación nunca es peor que el de la anterior. Es una sucesión que no crece y está acotada por el óptimo. Como el espacio es finito, en cada corrida se estabiliza en algún valor. Ese valor puede ser un óptimo local.

La tercera parte usa el teorema de Rudolph, de 1994, como marco de lo que ya construimos. Rudolph parte de un algoritmo que conserva al mejor, que es nuestro caso por el elitismo, y muestra que la probabilidad de alcanzar el óptimo tiende a uno cuando la mutación puede pasar de cualquier lista a cualquier otra. Aquí el elitismo ya asegura que el makespan campeón no empeora. La mutación de intercambio local (Local Swap) acepta el intercambio que mejora la lista, y así la búsqueda se concentra en las permutaciones mejores. La convergencia que presentamos es la que medimos enseguida: la proporción de corridas que están en el óptimo, o a una unidad, aumenta con las generaciones.

La cuarta parte es lo que sí medimos: la convergencia en probabilidad. Buscamos que la probabilidad de estar a una distancia épsilon del óptimo crezca con las generaciones y se acerque a uno. Esa proporción se estima como en una simulación de Montecarlo: se repite el algoritmo y se cuenta qué fracción de corridas llega, con su error estándar. La referencia de ese cálculo es Ross, 2013, capítulo 8. Los valores de cada corrida fluctúan, pero dentro de una banda que se va angostando.

### 3.4 Implementación

Para la implementación usamos el código público de la tesis, en Python con la biblioteca PyGAD (Python Genetic Algorithm). El ajuste de buffers necesita el resolvedor CPLEX (IBM), y la versión gratuita no admite modelos de este tamaño. Por eso hicimos un único cambio, que la aptitud use el makespan de la asignación a la máquina de menor carga, sin el ajuste de buffers. La representación, los operadores y los parámetros quedaron intactos. Las 27 instancias corren en unos 75 segundos en una computadora personal.

### 4. Resultados

Pasemos a los resultados. La tabla 2 del informe resume tres corridas en cada uno de los nueve tamaños. En ocho de ellos el mejor valor se encontró entre las generaciones 58 y 92, lo que muestra que la búsqueda sigue mejorando casi hasta el final. En las instancias de 50 pedidos el mejor apareció cerca del final, así que más generaciones podrían mejorar el resultado.

La excepción es la instancia de 3 etapas y 30 pedidos, donde el valor 500 aparece desde la primera generación y no cambia. No es una falla del algoritmo. En esa instancia la primera etapa tiene una sola máquina que acumula 493 unidades de trabajo, y ningún orden puede evitarlo. Los órdenes al azar dan entre 500 y 527, y la población inicial ya tenía uno de 500.

En la figura 3 comparamos la curva de la tesis con la nuestra en la instancia de 3 etapas y 10 pedidos. Las dos tienen forma de escalones, que es lo que produce el elitismo. El mejor nunca empeora y mejora a saltos.

Y ahora la parte más importante, la convergencia en probabilidad. Primero calculamos el óptimo exacto de la instancia de 3 etapas y 10 pedidos, evaluando las 3 millones 628 mil 800 permutaciones. El óptimo es 66, y solo 315 permutaciones lo alcanzan. Después hicimos 30 corridas independientes del algoritmo, con distintas semillas. Cada corrida evalúa en promedio unas 1450 permutaciones, alrededor del 0,04 por ciento del espacio.

La figura 4 muestra el resultado. Al inicio, el mejor de cada población está entre 68 y 72. La banda se va angostando y el promedio baja hasta 66,6 en la generación 100. Ninguna corrida llega al óptimo antes de la generación 47. En la generación 50 lo tiene el 7 por ciento de las corridas, y en la generación 100 el 57 por ciento, que son 17 de 30. Si aceptamos una unidad de diferencia, la proporción sube al 87 por ciento. Esto es la convergencia en probabilidad de la sección 3.3: la proporción crece con las generaciones y, a las 100, el 57 % está en el óptimo y el 87 % queda a una unidad.

### 5. Conclusiones

Para terminar, se cumplieron los tres objetivos planteados. Explicamos la representación y los operadores con sus variantes, presentamos el sustento teórico de la convergencia y medimos su convergencia en probabilidad.

La representación por permutación, junto con operadores basados en intercambios como el cruzamiento parcialmente mapeado (PMX) y el cruzamiento por intercambio (SX), garantiza que todo individuo sea un programa válido, cosa que el cruzamiento de un punto no logra. Los o-esquemas explican por qué los bloques cortos de buenos programas se conservan, y el elitismo asegura que el mejor valor nunca empeore. Y en la instancia pequeña, el 57 por ciento de las corridas llega al óptimo evaluando solo el 0,04 por ciento de las permutaciones.

Como limitaciones, la mutación de intercambio local (Local Swap) no cumple las condiciones de Rudolph, el código tiene detalles que difieren de lo que describe la tesis, y sin el resolvedor CPLEX no modelamos los buffers. Como recomendaciones, proponemos una mutación que pueda alcanzar cualquier permutación, más generaciones en las instancias grandes, usar la licencia académica de CPLEX y un criterio de parada basado en el error estándar.

Si preguntan en qué artículo se sustenta la convergencia, la frase de cierre es esta. Goldberg y Lingle, 1985, en Alleles, loci, and the traveling salesman problem (Alelos, loci y el problema del viajante), explican por qué los bloques cortos se conservan. Rudolph, 1994, respalda que, al conservar al mejor, el makespan campeón no empeora. Ross, 2013, capítulo 8, es el cálculo con el que esa mejora se ve en la proporción: 57 % en el óptimo y 87 % a una unidad.

Eso es todo. Muchas gracias, profesor, quedamos atentos a sus preguntas.

### De dónde sale cada parte

No se lee en la exposición. Sirve para saber, si preguntan, si la frase es del reporte, de la tesis o del código. El reporte es `reporte_tecnico.pdf`. La tesis es Mpourdakos (2025a). El código es el repositorio de la tesis, Mpourdakos (2025b), https://github.com/HliasMpGH/hffs-optimization-thesis.

**Si preguntan «¿en qué artículo está la convergencia?».** No es un solo artículo. Goldberg y Lingle (1985), Alleles, loci, and the traveling salesman problem (Alelos, loci y el problema del viajante), páginas 156 y 157 de las actas de Grefenstette, sustentan la supervivencia de los bloques. Rudolph (1994) es el teorema de óptimo global, y no se cumple la hipótesis de mutación. Ross (2013), capítulo 8, sustenta cómo se estima la proporción. El reporte junta las tres piezas en la sección 3.3.

**O-esquemas y la fórmula 0,88 y 0,56.** Reporte, sección 3.3, punto 1, ecuación (2). El artículo es Goldberg y Lingle (1985), Alleles, loci, and the traveling salesman problem (Alelos, loci y el problema del viajante), páginas 156 y 157, dentro de las actas de Grefenstette, Proceedings of the First International Conference on Genetic Algorithms and Their Applications. La tesis no define los o-esquemas ni publica esa fórmula. La probabilidad citada es la del cruzamiento parcialmente mapeado (PMX), no la del cruzamiento por intercambio (SX).

**Elitismo y la sucesión que no empeora.** Reporte, sección 3.3, punto 2, y tabla 1. En el código está en `src/opt/tuning.py`: se conservan `pop_size - 2` individuos, o sea 28 de 30. La tesis, sección V.2, publica población 30, 100 generaciones y probabilidad de mutación 0,3. No escribe el número 28.

**Rudolph y por qué no hay garantía de óptimo global.** Reporte, sección 3.3, punto 3. El teorema es Rudolph (1994). La mutación de intercambio local (Local Swap) se describe en la tesis, sección IV.1.5, citando a Guan y coautores (2023). El defecto, las dos ramas con `k - i` y la primera posición quieta, está en el código `src/opt/operator/mutation.py` y se declara en el reporte, sección 3.2. La tesis no describe ese defecto.

**Convergencia en probabilidad y el error estándar.** Reporte, sección 3.3, punto 4. La forma de estimar la proporción es Ross (2013), capítulo 8. La medición con las 30 corridas está en el reporte, sección 4, no en la tesis.

**Implementación sin buffers.** Reporte, sección 3.4. El código público es Mpourdakos (2025b), con la biblioteca PyGAD (Gad, 2024). En la tesis, sección III.3, un modelo de programación con restricciones ajusta los tiempos de los buffers; el detalle está en Vatikiotis y coautores (2024) y en el código `src/util/ffs_cp_modules.py`, que importa CPLEX. Quitar ese ajuste es una decisión de este reporte. Los 75 segundos también son de la sección 3.4.

**Tabla de los nueve tamaños.** Reporte, sección 4, tabla 2: tres corridas de la variante 0, sin buffers. Las 27 plantas están definidas en la tesis, sección V.1, y en el reporte, sección 2. El cuello de botella de 3 etapas y 30 pedidos, las 493 unidades y el rango 500 a 527, es del reporte, sección 4. La tesis, tabla III, solo se cita porque en ese tamaño el mejor también aparece muy temprano. Esos promedios de la tesis no son los 500 de la tabla 2.

**Figura de escalones.** Reporte, sección 4, figura 3. La curva de la tesis sale del repositorio, Mpourdakos (2025b), y usa CPLEX. La nuestra no. Lo comparable es la forma, no el número.

**Óptimo 66, 315 permutaciones y la figura de las 30 corridas.** Reporte, sección 4, figura 4. La enumeración de las 3 628 800 permutaciones es de este trabajo. La tesis no publica el óptimo 66 ni el 57 % ni el 87 %.

**Conclusiones, limitaciones y recomendaciones.** Reporte, sección 5. El 57 % y el 0,04 % salen de la sección 4. La licencia académica de CPLEX y el criterio de parada por error estándar, con la cita a Ross (2013), están en esa misma sección 5.
