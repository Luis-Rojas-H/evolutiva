# Guion de exposición — Metaheurísticas en la programación de la producción (HFFS)

## De qué trata y cómo nos repartimos

Presentamos la tesis de Ilias Mpourdakos (2025), que compara dos metaheurísticas, un Algoritmo Genético (AG) y una ALNS, para programar la producción en una planta tipo Hybrid Flexible Flow-shop (HFFS) y minimizar el tiempo total de producción (Cmax). Además, replicamos el AG con una base de datos propia (semilla 2025) y simulamos su primera generación paso a paso.

| Integrante | Bloque | Diapositivas | Tiempo |
| --- | --- | --- | --- |
| Integrante 1 | Problema e hipótesis | 1–6 | 5 min |
| Integrante 2 | Desarrollo y base de datos | 7–14 | 5 min |
| Integrante 3 | Simulación y cierre | 15–23 | 5 min |

Cada guion tiene unas 600 palabras, lo que equivale a 5 minutos hablando con calma. Las marcas **[Diap. N]** indican cuándo pasar de diapositiva. No hace falta decirlo palabra por palabra: úsenlo como guía y digan los números tal como aparecen.

---

## Integrante 1 — Problema e hipótesis (diap. 1–6)

**[Diap. 1 — Portada]**

Buenas tardes. Somos [Integrante 1], [Integrante 2] y [Integrante 3]. Vamos a presentar la tesis de Ilias Mpourdakos, de la Universidad de Economía y Negocios de Atenas, del año 2025. Compara dos métodos para programar la producción de una fábrica. Además de explicar la tesis, replicamos su algoritmo con una base de datos propia.

**[Diap. 2 — Hoja de ruta]**

La exposición tiene cuatro partes: el problema, la hipótesis, el desarrollo y la simulación. Yo presento el problema y la hipótesis. Luego [Integrante 2] explica cómo funciona el algoritmo y nuestros datos, y [Integrante 3] muestra la simulación paso a paso.

**[Diap. 3 — El problema]**

Una fábrica recibe pedidos y tiene que decidir un horario. Ese horario debe ser factible, es decir, respetar todas las reglas de la planta. Y debe ser bueno: aquí, bueno significa que el último trabajo termine lo antes posible. A ese tiempo final se le llama *makespan*, o Cmax, y es lo que queremos minimizar.

En la tabla ven cómo crece la dificultad. Con una sola máquina, solo hay que decidir el orden. En un flow-shop hay varias máquinas en serie. El caso de la tesis es el más complejo: el *Hybrid Flexible Flow-shop*. La planta tiene etapas en serie, cada etapa tiene varias máquinas en paralelo y algunos trabajos se saltan etapas. Por eso hay que decidir dos cosas a la vez: en qué orden entran los trabajos y en qué máquina se procesa cada uno.

**[Diap. 4 — Lo que lo hace único]**

Este problema viene de una fábrica real de motores y tiene tres particularidades.

Primero, no se programan trabajos sueltos sino órdenes, que son lotes de trabajos que van juntos. Segundo, mover una pieza de una máquina a otra tiene un tiempo de transporte que depende de las máquinas; en la planta lo hacen robots. Tercero, antes y después de cada máquina hay un buffer, un espacio de espera con capacidad limitada. Si el buffer está lleno, la pieza se queda en la máquina y la bloquea.

¿Por qué no buscar la solución perfecta? Porque el problema es NP-difícil. Con solo 8 órdenes hay 40 320 formas de ordenarlas, y con 50 órdenes el número tiene 65 dígitos. Por eso se usan metaheurísticas: métodos que encuentran soluciones muy buenas en un tiempo razonable, aunque sin garantizar el óptimo.

**[Diap. 5 — Hipótesis]**

La tesis compara un Algoritmo Genético con una búsqueda adaptativa de vecindario grande, o ALNS. Plantea tres hipótesis. La primera: con el mismo tiempo, el AG encuentra horarios con un Cmax menor. La segunda: la ALNS llega más rápido a su mejor solución, pero se estanca antes. La tercera: el operador de cruce define el equilibrio entre calidad y tiempo, y ajustar los parámetros mejora el resultado.

Para que la comparación sea justa, se usaron 27 instancias: plantas de 3, 6 y 9 etapas con 10, 30 y 50 órdenes. Cada método se corrió 3 veces por instancia. Además, la ALNS parte de la mejor solución inicial del AG y corre exactamente el mismo tiempo.

**[Diap. 6 — Resultados de la tesis]**

La tabla muestra el resultado: el AG obtiene un Cmax menor en 8 de los 9 tamaños. Y la ventaja crece con el tamaño del problema: con 50 órdenes y 6 etapas, el AG logra 544.7 frente a 604.1 de la ALNS, casi un 10 % mejor. La única excepción es la planta de 10 órdenes y 9 etapas, donde la ALNS gana por muy poco.

La segunda hipótesis también se cumple: la ALNS llega antes a su mejor solución. Por ejemplo, en la instancia más pequeña tarda 27.7 segundos y el AG 60.9.

Sobre la tercera, la tesis probó varios operadores de cruce. El más preciso es hasta 35 veces más lento, y el más rápido es el de peor calidad. El cruce SX queda en el medio, y por eso es el elegido.

Ahora [Integrante 2] va a explicar cómo funciona el algoritmo por dentro.

---

## Integrante 2 — Desarrollo y base de datos (diap. 7–14)

**[Diap. 7 — Del cromosoma al fitness]**

Gracias. Les voy a explicar cómo funciona el algoritmo genético por dentro.

Todo empieza con el cromosoma, que es simplemente un orden de entrada de las órdenes. Por ejemplo, 0, 3, 1, 5... significa que primero entra la orden 0, después la 3, y así sucesivamente.

Para saber qué tan bueno es ese orden, se construye el horario en dos pasos. Primero, la regla *least-load*: cada trabajo, en cada etapa, va a la máquina donde puede empezar más temprano, contando cuándo se libera la máquina y el tiempo de transporte. Segundo, un modelo de programación con restricciones ajusta los tiempos para que nunca se supere la capacidad de los buffers. Así se obtiene el Cmax del horario. El fitness, la nota del cromosoma, es 1 dividido entre Cmax: cuanto menor el Cmax, mejor la nota.

**[Diap. 8 — El Algoritmo Genético]**

El algoritmo imita la evolución. Empieza con 30 cromosomas al azar y calcula la nota de cada uno. Después, una ruleta elige dos padres: los cromosomas con mejor nota tienen más probabilidad de salir. Los padres se cruzan con el operador SX y producen dos hijos. Con probabilidad 0.3, uno de los hijos muta. Finalmente, se quedan los 28 mejores de la población y entran los 2 hijos. Este ciclo se repite 100 generaciones, que son los parámetros de la tesis.

**[Diap. 9 — Código del cruce SX]**

Este es el código del cruce SX, tomado del repositorio de la tesis. El hijo empieza siendo una copia del primer padre. Luego recorre las posiciones: donde no coincide con el segundo padre, hace un intercambio para parecerse a él. Después de cada intercambio evalúa al hijo, y en cuanto es mejor que el padre, se detiene.

A la derecha está el resumen de la ALNS, el otro método: destruye una parte de la solución y la reconstruye, y va aprendiendo qué operadores funcionan mejor. Nosotros nos enfocamos en el algoritmo genético.

**[Diap. 10 — Base de datos nueva]**

Para replicar el algoritmo creamos una base de datos nueva. Usamos las mismas reglas del generador de la tesis con la semilla 2025, así cualquiera puede obtener exactamente los mismos datos. Elegimos un tamaño pequeño para poder seguir cada paso: 3 etapas, 8 órdenes, 16 trabajos y 8 máquinas, repartidas 3, 2 y 3. Los números de los cuadros grises son las capacidades de los buffers, de 1 o 2 piezas. Algunos trabajos se saltan etapas, como indica la flecha naranja. La etapa 2 es el cuello de botella: solo tiene 2 máquinas y su buffer de entrada es de una pieza.

**[Diap. 11 — Los datos]**

Aquí están los datos completos. Los tiempos de proceso van de 2 a 15 unidades, y las órdenes más pesadas son la 5 y la 2. A la derecha están los tiempos de transporte entre máquinas.

**[Diap. 12 — Paso 1: población inicial]**

Con estos datos empieza la simulación. El primer paso genera 30 cromosomas al azar y calcula su Cmax. El mejor tiene 69, el peor 87 y la media es 77.57. Es decir, con los mismos pedidos y la misma planta, solo cambiando el orden de entrada, el tiempo total varía un 26 %. Por eso vale la pena optimizar.

**[Diap. 13 — El mejor horario]**

Así se ve el horario del mejor cromosoma, en un diagrama de Gantt. Cada fila es una máquina, cada color es una orden y el número es el trabajo. La línea punteada marca el final: 69 unidades de tiempo.

**[Diap. 14 — El peor horario]**

Y este es el peor, con 87. La orden 4 entra al final, y su trabajo 9 necesita 15 unidades en la última etapa, así que todo el horario termina tarde.

Ahora [Integrante 3] va a mostrar cómo el algoritmo mejora esta población.

---

## Integrante 3 — Simulación y cierre (diap. 15–23)

**[Diap. 15 — Paso 2: ruleta]**

Gracias. Ahora vamos a ver una generación completa, paso a paso.

El segundo paso es elegir a los padres con la ruleta. Cada cromosoma ocupa un segmento proporcional a su nota. Se sacan dos números al azar: el primero, 0.341, cae en el cromosoma 10, con Cmax 81; el segundo, 0.122, cae en el cromosoma 3, con Cmax 86. Curiosamente, ambos son peores que la media. Esto pasa porque las probabilidades quedan casi iguales, entre 2.96 % y 3.73 %. La ruleta presiona poco, y lo que asegura que el algoritmo avance es el elitismo.

**[Diap. 16 — Paso 3: cruce SX]**

El tercer paso es el cruce, y es donde ocurre lo interesante. El hijo 1 empieza como copia del padre 10, con 81. Primer intercambio: sube a 82, no mejora. Segundo: 82, tampoco. Tercero: baja a 80, mejora al padre y se detiene.

El hijo 2 empieza como copia del padre 3, con 86. Primer intercambio: 87, no mejora. Segundo intercambio: baja a 72. Con solo dos intercambios, este hijo es mejor que sus dos padres y que la media de toda la población.

**[Diap. 17 — Paso 4: mutación]**

El cuarto paso es la mutación. Se saca un número al azar: salió 0.949. Como es mayor que 0.3, esta vez no hubo mutación y los hijos pasaron tal cual.

Para mostrar cómo funciona, la tabla tiene un ejemplo forzando la mutación en el hijo 1. Se elige la posición 6 y se prueba intercambiarla con sus vecinas. El primer intercambio baja el Cmax de 80 a 77 y se acepta; los demás no mejoran y se rechazan. Resultado: 77.

**[Diap. 18 — Paso 5: reemplazo]**

El último paso es el reemplazo. Salen los dos peores cromosomas: el 3, con 86, que también había sido padre, y el 7, con 87. Entran los dos hijos, con 80 y 72.

Resultado: en una sola generación, la media baja de 77.57 a 76.87. El mejor se mantiene en 69, porque cada generación solo cambia 2 de los 30 cromosomas y la mejora es gradual.

**[Diap. 19 — 100 generaciones]**

¿Y si dejamos que el algoritmo siga? Repetimos el ciclo durante 100 generaciones, como en la tesis. La línea azul es el mejor Cmax: baja de 69 a 65, un 5.8 % mejor. La naranja es la media de la población, que también baja hasta acercarse al mejor.

**[Diap. 20 — El mejor horario final]**

Este es el horario ganador, con 65. La orden 5, la más pesada, entra segunda, y la orden 1, la más corta, entra al final. Así el trabajo 9 ya no retrasa el cierre, como pasaba en el peor horario.

**[Diap. 21 — Lo que encontramos en el código]**

Al ejecutar el código de la tesis encontramos cuatro cosas. Primero, la tesis usa un solver de IBM cuya versión gratuita no aceptaba el modelo, así que lo reescribimos con las mismas restricciones en OR-Tools, que es gratuito. Para validar, corrimos el algoritmo original de la tesis sobre nuestra base de datos: llegó a 66, y nuestra réplica a 65, una diferencia de 1.5 %. Segundo, la mutación tiene un error: nunca prueba los vecinos de la derecha. Tercero, en nuestra base de datos los buffers casi no influyen. Y cuarto, como vimos, la ruleta es poco selectiva.

**[Diap. 22 — Conclusiones]**

Para cerrar. El problema es difícil porque hay que decidir el orden y la máquina a la vez, con transporte y buffers. La tesis confirma que el algoritmo genético da mejores horarios que la ALNS en 8 de 9 tamaños, aunque la ALNS es más rápida. Y con nuestra simulación vimos cómo funciona por dentro: en una generación la media mejora, y en 100 generaciones el mejor horario baja de 69 a 65.

En la práctica, el algoritmo genético conviene cuando importa la calidad y se puede correr con anticipación, por ejemplo de noche. La ALNS conviene cuando se necesitan horarios rápidos.

**[Diap. 23 — Gracias]**

Muchas gracias. ¿Tienen alguna pregunta?

---

## Preguntas probables del profesor

Cada pregunta tiene asignado a quien debería responderla, según el bloque que expuso.

| Pregunta | Respuesta corta | Responde |
| --- | --- | --- |
| ¿Por qué no usar un método exacto? | Porque el problema es NP-difícil: con 50 órdenes, las combinaciones tienen 65 dígitos y un método exacto no termina en un tiempo razonable. | Integrante 1 |
| ¿Qué diferencia hay entre el AG y la ALNS? | El AG trabaja con una población de soluciones que se cruzan; la ALNS mejora una sola solución destruyéndola y reconstruyéndola en partes. | Integrante 1 |
| ¿Qué es el fitness? | La nota del cromosoma: 1 dividido entre Cmax. A menor Cmax, mejor nota. | Integrante 2 |
| ¿Para qué sirve la semilla? | Para que los datos y la simulación sean reproducibles: con la semilla 2025, cualquiera obtiene exactamente los mismos números. | Integrante 2 |
| ¿Por qué OR-Tools y no el solver de IBM? | La versión gratuita de IBM no aceptaba el modelo por su tamaño. Reescribimos las mismas restricciones en OR-Tools, que es gratuito. | Integrante 2 |
| ¿Es el mismo código de la tesis? | Es la misma lógica, no el mismo código. Lo reescribimos para ver cada paso, y al comparar con el original da 65 contra 66, una diferencia de 1.5 %. | Integrante 2 |
| ¿El diagrama de Gantt viene de la tesis? | No. La tesis solo reporta el Cmax; el Gantt lo programamos nosotros para visualizar los horarios. | Integrante 2 |
| ¿Por qué la ruleta eligió padres malos? | Porque con fitness = 1/Cmax las probabilidades quedan casi iguales (2.96 % a 3.73 %). Es una debilidad del método; lo compensa el elitismo. | Integrante 3 |
| ¿Por qué el mejor no mejoró en la generación 1? | Porque cada generación solo cambia 2 de 30 cromosomas. La mejora es gradual: el mejor baja a 65 en las 100 generaciones. | Integrante 3 |
| ¿Cuál es el error de la mutación? | Cuando debería probar el vecino de la derecha, vuelve a probar el de la izquierda, así que nunca explora hacia la derecha. | Integrante 3 |
| ¿Por qué no mutaron los hijos? | Porque el número al azar fue 0.949, mayor que la probabilidad de mutación de 0.3. | Integrante 3 |
