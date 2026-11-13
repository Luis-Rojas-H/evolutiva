# Réplica y exposición de la tesis de Mpourdakos (2025)

Guía de estudio para la calificada. Sirve para entender el trabajo, exponerlo y responder preguntas. Los números de la simulación salen de correr `hffs_replica.py` con la semilla 2025. Los números de la comparación entre el algoritmo genético y la ALNS salen de las tablas III y V de la tesis. Cada cifra se lee en su cuadro.

Documento base: Ilias Mpourdakos, *A Comparison Between Metaheuristics in Production Scheduling Optimization*, Athens University of Economics and Business, julio de 2025. Supervisor: Ioannis Mourtos. Repositorio del autor: https://github.com/HliasMpGH/hffs-optimization-thesis

---

## 1. Cómo está armado este trabajo

La tesis compara dos metaheurísticas para programar una planta. Esta calificada hace dos cosas con eso.

La primera es recoger el algoritmo genético de la tesis, con los parámetros con los que la tesis lo enfrentó a la otra metaheurística, y usarlo para resolver una planta concreta. Esos parámetros son población 30, 100 generaciones y probabilidad de mutación 0,3. La planta es pequeña a propósito: 3 etapas y 8 órdenes. La semilla de la demostración es 2025, la misma del cuaderno de parámetros. La tesis no imprime ese número. Fija el genético, y esta corrida usa ese genético.

La segunda es mostrar la primera generación con los sorteos que esa semilla produce. El primer sorteo de mutación sale 0,964, por encima de 0,3, así que en esa vuelta el operador no actúa. La primera mutación real de la misma corrida llega en la generación 5, con \(u = 0{,}215\), y acepta un intercambio que baja un candidato de 90 a 89. No se fuerza la probabilidad.

Dos resultados, y no hay un tercero:

| Qué | Genético | ALNS | Quién queda mejor |
|---|---|---|---|
| Tesis, 50 órdenes × 6 etapas. Tablas III y V. Mismo tiempo de cómputo. | 544,66 | 604,11 | El genético, en makespan. |
| Semilla 2025. 8 órdenes, 3 etapas, máquinas 2, 3 y 2. La planta que se corre. | 83 en cerca de 0,11 s | 83 en cerca de 0,26 s | Empate en makespan. El genético tarda menos. |

Lo que no se hace, y no hay que prometer:

- No se vuelven a correr las 27 plantas de la tesis. El 544,66 y el 604,11 se citan, no se recalculan.
- La ALNS sí se corre, solo en la planta de la semilla 2025. No sustituye las nueve familias.
- No se usa IBM CPLEX. El repositorio lo necesita y es de pago. El modelo de buffers se resuelve con OR-Tools.

Archivos de esta carpeta:

| Archivo | Para qué |
|---|---|
| `hffs_replica.py` | Código comentado de la réplica. |
| `AG_HFFS_Colab.ipynb` | Corrida corta. Al final imprime los dos resultados. |
| `AG_HFFS_Colab_Didactico.ipynb` | Respaldo con el código partido, las tablas y los gráficos. |
| `slides/exposicion.pdf` | Diapositivas. Incluye los cinco gráficos de la semilla 2025 y de las nueve filas. |
| `estudio_replica_y_exposicion.md` | Esta guía. |
| `prompts_notebooklm.md` | Prompts de audio, video y quiz. |

La carpeta `calificada3` conserva la tesis y un cuaderno anterior. Ese cuaderno usa el número de semilla 2025, y además el generador de máquinas del repositorio y el azar antiguo de NumPy. Sus makespan, de 69 a 65, pertenecen a esa otra construcción. La corrida de esta carpeta sortea las máquinas como dice la sección V.1 y usa `default_rng`. Con la semilla 2025 el campeón se queda en 83 y la media baja de 92,23 a 83.

---

## 2. Siglas y palabras que hay que poder definir

**HFFS.** Hybrid Flexible Flow-shop. Planta con etapas en serie. Cada etapa tiene una o varias máquinas en paralelo. Un trabajo puede saltarse etapas. No vuelve atrás.

**HFS.** Hybrid flow-shop. Como el anterior, pero a veces la literatura no deja saltar etapas. En la tabla I de la tesis, la referencia de Naderi aparece como HFS. El problema de la tesis es HFFS.

**Flow-shop.** Todos los trabajos pasan por las mismas máquinas, en el mismo orden.

**PFSP.** Permutation flow-shop. Flow-shop en el que, además, el orden de los trabajos se conserva en todas las máquinas. Johnson lo estudió en 1954. La tesis lo usa solo como escalón para llegar al HFFS. No es el problema que se resuelve.

**Job-shop.** Cada trabajo puede tener su propia ruta de máquinas. Más libre que un flow-shop.

**Orden.** Grupo de trabajos de un mismo cliente. En el cromosoma, la unidad es la orden, no el trabajo suelto. En la muestra hay 8 órdenes y 16 trabajos.

**Makespan.** El instante en que termina el último trabajo. Es el objetivo. Se denota \(C_{\max}\). Menor es mejor.

**Fitness.** La nota de un cromosoma. Aquí es \(1/C_{\max}\). A menor makespan, mayor nota. Sirve para la ruleta, que premia notas altas.

**Cromosoma.** Una solución escrita para el genético. Aquí es una permutación de las órdenes: una lista en la que cada orden aparece una vez.

**Población.** El conjunto de cromosomas vivos. Son 30.

**Generación.** Una vuelta del ciclo: evaluar, elegir padres, cruzar, mutar y reemplazar.

**Ruleta.** Selección en la que la probabilidad de un cromosoma es su fitness dividido por la suma de todos los fitness.

**Cruce, o crossover.** Mezclar dos padres para armar hijos.

**SX.** Swap crossover, tomado de Guan y otros (2023). El hijo nace como copia de un padre y, posición a posición, intercambia genes para parecerse al otro. Se detiene en el primer intercambio que mejora al padre de partida.

**LJMPX y MPOBX.** Otros dos cruces, de Sioud y otros (2013). La tesis los encontró más precisos y mucho más lentos. No se usan en la comparación final ni en esta réplica.

**PUX.** Cruce uniforme, de Zandieh. En la tesis fue el más rápido y el de peor calidad.

**Mutación.** Un cambio pequeño en un hijo, para no quedarse siempre en las mismas listas. Aquí es un intercambio local.

**Local swap.** Se elige una posición y se prueba intercambiarla con vecinos a distancia 1, 2 y 3, a la izquierda y a la derecha. Solo se acepta el intercambio si el fitness sube.

**Elitismo.** Conservar a los mejores. Aquí se quedan las 28 mejores listas y entran los 2 hijos. El mejor de la población no puede salir en esa generación, salvo que un hijo sea todavía mejor y el viejo mejor quede entre los 28.

**ALNS.** Adaptive Large Neighborhood Search. Búsqueda de vecindario grande y adaptativa. Trabaja sobre una sola lista: le quita un trozo y lo reconstruye. Va dando más peso a los operadores que han funcionado.

**LNS.** Large Neighborhood Search, el método anterior, sin la adaptación de pesos. Shaw, 1997. La versión adaptativa es de Ropke y Pisinger, 2006.

**Least-load.** Regla de asignación. El trabajo entra a la máquina de la etapa donde puede empezar antes, teniendo en cuenta cuándo se libera la máquina y cuánto tarda el viaje.

**Buffer, o WIP.** Espacio de espera delante (entrada) o detrás (salida) de una máquina. WIP son las siglas de work in progress. Si no hay puesto, el trabajo no puede avanzar.

**CP.** Constraint programming, programación con restricciones. Sirve para mover las horas de inicio y fin hasta cumplir los buffers, sin cambiar la asignación que ya hizo least-load.

**CPLEX y CP Optimizer.** Solver de IBM. El archivo `src/util/ffs_cp_modules.py` del repositorio importa `docplex.cp.model.CpoModel` y `cplex`. La edición gratuita limita el tamaño. Por eso esta réplica no lo usa.

**OR-Tools CP-SAT.** Solver gratuito de Google. Resuelve el modelo de intervalos de los buffers en esta réplica.

**Metaheurística.** Método de búsqueda para problemas en los que mirar todas las soluciones no cabe en el tiempo. No garantiza el óptimo. Si está bien armado, se acerca.

**NP-difícil.** Clase de problemas para los que no se conoce un algoritmo que encuentre el óptimo en tiempo razonable cuando el caso crece. La tesis lo usa, junto con las citas [27], [11] y [7], para justificar que no busca un método exacto.

**RPD.** Relative percentage difference. Es la distancia relativa de una solución a una referencia: la solución menos la referencia, dividido por la referencia. En la tesis, dentro de cada algoritmo, la referencia es el mejor que ese algoritmo obtuvo en instancias del mismo tamaño. No es una cota del óptimo. Por eso el RPD de la tesis no se compara con el de otros artículos.

**Semilla.** Número que fija el azar. La semilla 2025 fija la planta y el genético de esta demostración. Sin ella, cada corrida saldría distinta. La tesis no publica esa semilla. Publica los parámetros 30, 100 y 0,3.

**TPE y Optuna.** El ajustador con el que la tesis, al final, prueba otros tamaños de población y otras probabilidades de mutación. No forma parte de la comparación principal. Esta réplica no lo usa. Se queda con 30, 100 y 0,3.

**AG, o GA.** Algoritmo genético. El único método evolutivo de la tesis. La ALNS no lo es: no mantiene una población que se reproduce.

---

## 3. El problema, en el orden en que conviene contarlo

### 3.1 La decisión

Llega un conjunto de órdenes. Cada orden trae uno o varios trabajos. La planta tiene etapas en fila. En cada etapa hay máquinas que hacen el mismo tipo de operación. Hay que entregar un horario factible y corto.

Factible quiere decir: se respeta el orden de las etapas de cada trabajo, una máquina no procesa dos trabajos a la vez, se paga el viaje entre máquinas y no se ocupa más buffer del que hay.

Corto quiere decir: el makespan es el menor que el método haya encontrado. No se afirma que sea el mínimo matemático.

### 3.2 Qué puede hacerse en paralelo

En una etapa pueden avanzar a la vez tantos trabajos como máquinas tenga esa etapa. En la muestra, la etapa 1 tiene 2, la etapa 2 tiene 3 y la etapa 3 tiene 2.

Un trabajo no se parte entre máquinas ni hace dos etapas a la vez. Termina una y, después del viaje, sigue.

Etapas distintas sí trabajan a la vez: mientras unos siguen en la primera, otros ya van en la segunda. La línea no espera a vaciar una etapa.

Los trabajos de una misma orden van seguidos en la lista. Eso no impide que, si hay dos máquinas libres, dos trabajos de la misma orden avancen a la vez. «Van juntos» se refiere al cromosoma, no a que uno espere siempre al otro.

### 3.3 De dónde salen los tiempos

La fábrica de motores es real solo como origen de las tres reglas: órdenes, viajes y buffers. La tesis no publica una tabla de tiempos medidos en esa fábrica.

La sección V.1 genera los casos. De Naderi, Gohari y Yazdani (2014), referencia [11], toma: etapas en {3, 6, 9}, máquinas por etapa entre 1 y 3, tiempos de proceso entre 2 y 15, y probabilidad 0,2 de saltarse una etapa. El autor añade órdenes de 1 a 3 trabajos, buffers de 1 o 2, y el viaje igual a un entero entre 1 y 4 multiplicado por la distancia entre etapas.

Son 27 casos: 3 cantidades de etapas, por 3 cantidades de órdenes (10, 30 y 50), por 3 versiones. Cada método se corre 3 veces. El código y los casos están en el repositorio, carpeta de entrada del proyecto.

Esta réplica usa esas mismas reglas para una sola planta de 8 órdenes. Ocho no es un tamaño de la tesis. Es el tamaño de la muestra, para poder mirar la mutación. Las máquinas no se reparten con el truco del generador del repositorio (un total entre \(2|S|\) y \(3|S|\)). Se sortean por etapa con un entero de 1 a 3, que es lo que dice el párrafo V.1, y se exige que alguna etapa tenga más de una, porque si no el problema no sería híbrido.

Hay un detalle que sí se toma del generador publicado: el buffer de entrada de la primera etapa y el de salida de la última se dejan sin límite. Ahí entra la materia prima y sale el producto. El resto de buffers sale entre 1 y 2.

### 3.4 Por qué un genético

Con 8 órdenes hay \(8! = 40\,320\) listas. Con 10 ya son 3.628.800. Con 50, el factorial tiene 65 cifras. Y cada lista, además, hay que traducirla a máquinas y a horas.

La sección IV de la tesis descarta el método exacto para un caso de planta: el problema es NP-difícil y los modelos enteros no escalan. La referencia [11] es uno de los trabajos que muestran ese límite. No hace falta abrir los cuatro modelos MILP de Naderi para la exposición. Basta la conclusión que la tesis usa: a partir de unos pocos trabajos, el exacto no termina, y se pasa a una metaheurística.

El genético está elegido porque la literatura de flow-shop lo usa mucho y porque se deja adaptar a una permutación de órdenes. La ALNS está elegida porque rompe y rearma la lista, algo útil cuando hay muchas restricciones. La tesis no inventa ninguno de los dos. Los compara.

---

## 4. El genético, pieza por pieza

No tiene un nombre de variante. No es NSGA-II, no lleva recocido por dentro y no es multiobjetivo. Es el esquema clásico, con las piezas de las secciones IV.1 y V.2.

### 4.1 Codificación

Cromosoma = permutación de órdenes. Longitud 8 en la muestra. Cada orden aparece una vez. Decodificar es aplicar least-load y, cuando se certifica un horario, el modelo de buffers.

### 4.2 Población inicial

30 permutaciones uniformes al azar. La tesis lo hace así. El repositorio también, en la clase PopulationGeneration. No se mete una solución construida a mano.

### 4.3 Fitness

\(1/C_{\max}\). Durante la búsqueda, \(C_{\max}\) es el de least-load. En los horarios que se enseñan, OR-Tools confirma esa cifra. En la semilla 2025, los cinco horarios certificados dan el mismo número por los dos caminos, con estado OPTIMAL. En esta planta, en esas listas, el buffer no llega a retrasar el cierre.

Eso no autoriza a decir que los buffers no importan en la tesis. En la tesis forman parte del problema. En esta muestra, para las listas que se muestran, no cambian el makespan.

### 4.4 Ruleta

Si el cromosoma \(i\) tiene fitness \(f_i\), su probabilidad es \(f_i\) dividido por la suma de los fitness. Se sacan dos números entre 0 y 1 y se mira en qué tramo caen. Pueden salir, en teoría, dos veces el mismo padre. En esta corrida no pasó.

Como el fitness es un uno partido por un makespan que se mueve en una banda (entre 83 y 101), las probabilidades quedan entre 3,0 % y 3,7 %. La ruleta presiona poco. El avance fuerte no sale de elegir siempre al mejor padre. Sale de probar hijos y de no tirar a los buenos.

### 4.5 Cruce SX

Está en `src/opt/operator/crossover.py`, método `swap`. La réplica hace lo mismo.

El hijo parte como copia del padre A. Se recorre cada posición. Si ya coincide con el padre B, se sigue. Si no, se busca dónde está en el hijo el valor que B tiene en esa posición, y se intercambian. Después de cada intercambio se evalúa. Si el fitness supera al del padre A, se devuelve ese hijo y no se sigue. Si se acaba la lista sin mejorar, se devuelve el hijo ya totalmente acercado a B, aunque haya quedado peor.

Por eso, en la muestra, un hijo baja de 89 a 87 y se detiene, y el otro parte de 87 y termina en 89. El segundo caso no es un fallo de la corrida. Es lo que el operador hace cuando ningún intercambio gana.

La tesis produce dos hijos. El código cruza A con B y B con A.

### 4.6 Mutación, y el error del repositorio

La sección IV.1.5 dice que la mutación es el local swap de Guan y otros: cambiar un tramo corto del hijo mediante intercambios dentro de ese tramo.

El archivo `src/opt/operator/mutation.py` no hace eso del todo. Elige una posición \(k\). Para distancias 1, 2 y 3:

- si \(k - i > 0\), intercambia \(k\) con \(k - i\) (izquierda);
- si \(k + i\) cabe en la lista, vuelve a intercambiar \(k\) con \(k - i\).

La segunda rama debía usar \(k + i\). Además, la condición \(k - i > 0\) deja fuera el índice 0, y un índice negativo en NumPy envuelve al final del arreglo.

Esta réplica prueba de verdad la izquierda y la derecha, a distancia 1, 2 y 3, siempre que el destino exista. Acepta el intercambio solo si el fitness sube, y el siguiente intento ya ve la lista modificada. Se muta como máximo un hijo, elegido al 50 %, y solo si el número al azar \(u\) no supera 0,3. Eso último sí está en el repositorio, y se conserva.

En la semilla 2025 la primera mutación que sí se aplica está en la generación 5, sobre la posición 0. En el borde izquierdo no hay vecino, así que los intentos van a la derecha. El que se acepta es el de distancia 2, y baja el candidato de 90 a 89. Con el código publicado, esa rama habría vuelto a mirar a la izquierda, que en la posición 0 no existe, y este intercambio no habría salido igual.

### 4.7 Reemplazo

`keep_elitism = pop_size - 2` en `src/opt/tuning.py`. Con población 30, entran los dos hijos y se quedan las 28 mejores listas viejas. Los hijos entran aunque sean peores que alguna lista que se fue. El mejor viejo está entre las 28, así que no se pierde, salvo que se compare luego y un hijo lo supere en la generación siguiente.

La tesis escribe 30, 100 y 0,3. No escribe la cifra 28. Esa cifra es del código con el que la tesis corrió PyGAD. La réplica la usa para parecerse a esa corrida, y al exponer conviene decirlo así.

### 4.8 Parámetros que no se tocan

Población 30. Generaciones 100. Probabilidad de mutación 0,3. Cruce SX. Ruleta. Dos padres. Esos son los de la comparación contra la ALNS, antes del ajuste fino con Optuna. El ajuste fino de la tesis mejora un poco el genético. No es la corrida que se está replicando.

---

## 5. La muestra, semilla 2025

La semilla 2025 es la del cuaderno de parámetros. Los parámetros del genético son los de la sección V.2: población 30, 100 generaciones, probabilidad de mutación 0,3, ruleta, dos padres y cruce SX. La tesis no publica la semilla. Publica esos parámetros, y esta corrida los usa.

### 5.1 La planta

Tres etapas. Máquinas: 2 en la primera, 3 en la segunda, 2 en la tercera. Ocho órdenes, 16 trabajos.

Buffers. Etapa 1: entrada sin límite, salida de 1. Etapa 2: entrada de 2, salida de 1. Etapa 3: entrada de 1, salida sin límite. Todas las máquinas de una etapa comparten esas capacidades.

Tiempos de proceso. Un 0 significa que el trabajo se salta esa etapa.

| Orden | Trabajo | Etapa 1 | Etapa 2 | Etapa 3 |
|---|---|---|---|---|
| 0 | 0 | 8 | 3 | 3 |
| 0 | 1 | 2 | 5 | 0 |
| 0 | 2 | 3 | 11 | 10 |
| 1 | 3 | 3 | 5 | 2 |
| 2 | 4 | 13 | 14 | 0 |
| 2 | 5 | 12 | 9 | 2 |
| 2 | 6 | 11 | 5 | 5 |
| 3 | 7 | 11 | 14 | 7 |
| 3 | 8 | 3 | 0 | 6 |
| 4 | 9 | 9 | 0 | 15 |
| 5 | 10 | 13 | 9 | 14 |
| 5 | 11 | 9 | 3 | 11 |
| 5 | 12 | 8 | 11 | 7 |
| 6 | 13 | 15 | 5 | 10 |
| 7 | 14 | 10 | 4 | 0 |
| 7 | 15 | 7 | 3 | 12 |

### 5.2 Población inicial

30 listas. Makespan mínimo 83, máximo 101, media 92,23. Hay dos listas en 83: la 14, \([4, 5, 3, 0, 7, 1, 6, 2]\), y la 17, \([3, 7, 4, 0, 5, 1, 6, 2]\). El peor es el cromosoma 1, \([2, 0, 3, 7, 1, 6, 5, 4]\), con 101.

De 83 a 101 hay 18 unidades, un 21,7 % sobre el mejor, solo por el orden de entrada.

### 5.3 Padres

Giro 0,244. Cae en el cromosoma 7: \([4, 0, 6, 5, 3, 1, 2, 7]\), makespan 89.

Giro 0,674. Cae en el cromosoma 20: \([5, 3, 4, 0, 6, 7, 1, 2]\), makespan 87.

Ninguno es una de las dos listas de 83. Las probabilidades van de 3,0 % a 3,7 %.

### 5.4 Cruce, hijo primero

Parte del cromosoma 7, makespan 89. Se detiene en el primer intercambio que mejora.

| Paso | Intercambio | Makespan | Qué pasa |
|---|---|---|---|
| 0 | — | 89 | Copia del padre |
| 1 | posiciones 0 y 3 | 90 | No mejora |
| 2 | posiciones 1 y 4 | 90 | No mejora |
| 3 | posiciones 2 y 3 | 90 | No mejora |
| 4 | posiciones 3 y 4 | 87 | Mejora, y el operador se detiene |

Hijo: \([5, 3, 4, 0, 6, 1, 2, 7]\), makespan 87.

### 5.5 Cruce, hijo segundo

Parte del cromosoma 20, makespan 87. Ningún intercambio lo supera. El operador recorre las diferencias y devuelve el final, peor que el padre.

| Paso | Intercambio | Makespan |
|---|---|---|
| 0 | — | 87 |
| 1 | 0 y 2 | 87 |
| 2 | 1 y 3 | 87 |
| 3 | 2 y 4 | 87 |
| 4 | 3 y 4 | 87 |
| 5 | 5 y 6 | 87 |
| 6 | 6 y 7 | 89 |

El hijo que sigue es \([4, 0, 6, 5, 3, 1, 2, 7]\), makespan 89.

### 5.6 La mutación en la primera generación, y la primera que sí ocurre

En la generación 1, \(u = 0{,}964\). Supera 0,3, así que no hay mutación. Los dos hijos entran como los dejó el cruce: 87 y 89. Eso es el parámetro de la tesis funcionando: a veces el operador no se llama.

La primera vez que \(u\) cae por debajo de 0,3 es la generación 5, con \(u = 0{,}215\). Le toca al segundo hijo. El pivote es la posición 0. A la izquierda no hay casilla, así que los tres intentos van a la derecha.

| Lado | Distancia | Makespan del candidato | Decisión |
|---|---|---|---|
| Derecha | 1 | 90 | Se rechaza |
| Derecha | 2 | 89 | Se acepta |
| Derecha | 3 | 89 | Se rechaza |

El hijo queda \([5, 0, 4, 7, 3, 2, 6, 1]\), makespan 89. El candidato de partida, al salir del cruce de esa generación, estaba en 90.

### 5.7 Reemplazo de la primera generación

Salen los cromosomas 12 y 1, con makespan 99 y 101. Entran 87 y 89.

| | Generación 0 | Generación 1 |
|---|---|---|
| Mejor | 83 | 83 |
| Media | 92,23 | 91,43 |

El mejor no se mueve. Los hijos no alcanzan a 83, y el elitismo conserva las dos listas que ya estaban en 83. La media baja.

### 5.8 Cien generaciones

El mejor sigue en 83 durante las 100 generaciones. La media llega a 83 en la generación 40 y ahí se queda: al final las 30 listas tienen makespan 83, repartidas en 6 permutaciones distintas. Una de ellas es la campeona inicial \([4, 5, 3, 0, 7, 1, 6, 2]\). Otra, la que el mínimo de la población final entrega primero, es \([4, 5, 1, 0, 3, 7, 6, 2]\). Las dos valen 83.

En esta planta el genético no baja el campeón. Sí concentra la población en la calidad de ese campeón. Es el resultado de la semilla 2025 con los parámetros de la tesis, y se dice así.

OR-Tools certifica como óptimo el makespan de least-load en cinco listas: un mejor inicial (83), el peor inicial (101), el primer hijo de la generación 1 (87), el segundo hijo (89) y una lista final de 83. El modelo de buffers no les cambia el número.

La búsqueda interna usa least-load en todas las evaluaciones, no el CP en cada una. El motivo es de tiempo: un CP por lista, con cientos de listas, no cabe en una demostración, y en los horarios que importan el CP da la misma cifra. El repositorio sí llama al CP en cada evaluación, con un límite de 10 segundos e IBM. Aquí el sustituto gratuito se usa para certificar, que es donde un profesor puede pedir el horario de verdad.

### 5.9 La ALNS en la misma planta

El código está en `hffs_replica.py`, a partir de `OperadoresALNS`, y en las secciones 9 y 10 del cuaderno didáctico. Sigue a `src/opt/alns.py`: seis formas de quitar órdenes y cuatro de volver a ponerlas, pesos con \(r = 0{,}9\), y si la quita es un bloque la reconstrucción también lo es. El costo es el makespan de least-load. El repositorio usa CPLEX y para cuando se acaba el tiempo del genético. Aquí el reloj de la fórmula de aceptación avanza con la iteración, y el presupuesto es de 400 iteraciones, para que la semilla 2025 repita el mismo número.

La ALNS arranca en \([4, 5, 3, 0, 7, 1, 6, 2]\), la mejor lista de la población inicial. La primera iteración quita las órdenes 5, 0, 7, 1 y 3 y el bloque las devuelve al mismo sitio: el makespan sigue en 83. La primera lista distinta aparece en la iteración 3, al quitar 2 y 4 y rearmarlas al azar: \([2, 5, 3, 0, 7, 1, 6, 4]\), con makespan 95. Se rechaza. Al cabo de las 400, el mejor sigue en 83. OR-Tools lo certifica en óptimo.

Con 8 órdenes hay \(40\,320\) listas. Se evaluaron todas con least-load: el menor makespan es 83 y lo alcanzan 332 listas. La población inicial ya tenía dos. Por eso, en esta planta, genético y ALNS empatan en 83. Ese empate no contradice el 8 de 9 de la tesis: la tesis mide plantas de 10, 30 y 50 órdenes, donde la población inicial no trae ya el mejor horario.

El caso de la tesis que conviene citar, cuando se quiere ver al genético por delante, es 50 órdenes por 6 etapas: 544,66 frente a 604,11, con el mismo tiempo de cómputo. En la semilla 2025 esa ventaja de calidad se invierte en un empate. El tiempo, en cambio, no queda igual. En esta máquina, sin contar la certificación de OR-Tools, la búsqueda del genético dura cerca de 0,11 s y las 400 iteraciones de la ALNS cerca de 0,26 s. Son tres tomas, y en las tres el orden se mantiene. No son los 60,9 s y 27,7 s de la tesis: aquellos son el tiempo hasta el mejor horario en el caso publicado más pequeño, con CPLEX y con el mismo presupuesto de reloj para los dos. Aquí cada método para por su regla, 100 generaciones o 400 iteraciones, y una reconstrucción de la ALNS evalúa varias listas. Por eso, en la planta chica, la ALNS tarda más aunque no mejore el 83.

## 6. Lo que la tesis midió, y cómo decirlo

Sección V.5: la ALNS da peor calidad que el genético en casi todos los tipos de instancia. Contando las tablas III y V, son 8 de 9. Cada fila promedia tres versiones del caso y tres corridas. Los dos métodos tuvieron el mismo tiempo de computadora. La ALNS empezó en la mejor lista de la población inicial del genético.

| Órdenes × etapas | Genético | ALNS |
|---|---|---|
| 10 × 3 | 83,88 | 87,89 |
| 30 × 3 | 475,51 | 477,00 |
| 50 × 3 | 286,70 | 287,56 |
| 10 × 6 | 121,33 | 134,11 |
| 30 × 6 | 275,03 | 293,22 |
| 50 × 6 | 544,66 | 604,11 |
| 10 × 9 | 181,95 | 181,56 |
| 30 × 9 | 381,53 | 408,22 |
| 50 × 9 | 490,68 | 528,67 |

La diferencia grande está en las plantas de 6 etapas. El caso para citar es 50 × 6: 544,66 frente a 604,11, cerca de un 11 % sobre el makespan del genético. La tesis no escribe ese porcentaje. Lo escribe el lector al restar las columnas. La única fila en que la ALNS es menor es 10 × 9, por 0,39 unidades. Esa fila es la excepción publicada. La semilla 2025 es otra cosa: un empate en 83, con tiempos de búsqueda distintos, y está contada en la sección 5.9.

La tesis explica la ventaja por el ritmo. La ALNS halla su mejor lista pronto. En el caso más pequeño tarda unos 27,7 segundos, y el genético unos 60,9, en tiempo de computadora, no en makespan. Después la ALNS se estanca. El genético, con el mismo tiempo, sigue bajando.

Conclusión de la sección VI, que es la frase de cierre: el genético conviene cuando el horario debe ser el más corto y se puede calcular con antelación. La ALNS conviene cuando hacen falta muchos planes rápido o la planta cambia seguido.

Dos cuidados al hablar de la tabla:

Una fila no se compara con otra. El 30 × 3 tiene makespan 475 y el 50 × 3 tiene 287 porque son sorteos distintos, con otros tiempos y otras máquinas. No porque cincuenta órdenes acaben antes.

Tampoco se compara el 83 de la semilla 2025 con el 83,88 de la fila 10 × 3. Una cifra es una planta de 8 órdenes creada para la exposición. La otra es un promedio de la tesis, sobre plantas de 10 órdenes. La cercanía de los dos números es una coincidencia de la semilla.

El cruce de la comparación es SX, no el más preciso. LJMPX junto con MPOBX dio mejor calidad y tardó hasta decenas de veces más (en la muestra de cruces de la tesis, 1.086 segundos, 8.779 y 14.413 según el tamaño). PUX fue el más rápido y el peor. SX quedó en medio, y por eso la tesis lo usa en el resto de experimentos. Esta réplica hace lo mismo.

---

## 7. Mapa del código

`hffs_replica.py` es el archivo que hay que poder abrir y explicar. El notebook de Colab lo carga y lo corre. No hay dependencia de PyGAD, Optuna, docplex ni cplex.

| Función | Qué hace | De dónde sale la idea |
|---|---|---|
| `generar_instancia` | Sortea órdenes, tiempos, máquinas, viajes y buffers | Sección V.1, con el matiz de los buffers extremos tomado del generador |
| `least_load` | Asigna cada trabajo a la máquina que lo empieza antes | `ffs_assignment` del repositorio |
| `ajustar_buffers` | Modelo de intervalos: espera, proceso y espera, más el viaje | `ffs_wip` del repositorio, pasado a OR-Tools |
| `Evaluador` | Cachea el makespan. El CP solo si se pide horario | Decisión de esta réplica, explicada en la sección 5.8 |
| `ruleta` | Dos padres según el fitness | PyGAD, selección `rws` |
| `cruce_sx` | Intercambios hasta la primera mejora | `Crossover.swap` |
| `mutacion_local_swap` | Vecinos a izquierda y derecha | Texto IV.1.5; corrige `mutation.py` |
| `paso_generacion` | Una vuelta completa y el reemplazo 28 + 2 | `tuning.py` |
| `correr` | Población, primera generación con traza, y 100 generaciones | El experimento de la exposición |
| `correr_alns` | 400 iteraciones sobre la mejor lista inicial del genético | `src/opt/alns.py`, con least-load en lugar de CPLEX |

El modelo de buffers, en corto. Para cada trabajo asignado a una máquina hay tres intervalos: espera antes, proceso (duración al menos el tiempo de proceso) y espera después. El proceso empieza cuando acaba la espera anterior. El viaje enlaza la salida de una etapa con la entrada de la siguiente. Una máquina no solapa dos procesos. El buffer de entrada y el de salida limitan cuántas esperas coinciden. Se minimiza el makespan. El repositorio, además, permite que el proceso se alargue: eso representa que la pieza se queda en la máquina si no puede salir. OR-Tools hace lo mismo, porque la duración del proceso tiene un mínimo y no un máximo cerrado, salvo el horizonte.

---

## 8. Cómo resolver un problema nuevo con este método

Este es el uso que se le puede contar al profesor. La tesis no es solo un texto para resumir. Deja un procedimiento.

1. Escribir la planta. Cuántas etapas, cuántas máquinas en cada una, qué órdenes entran, cuántos trabajos trae cada orden, cuánto tarda cada trabajo en cada etapa, cuánto tarda cada viaje y cuántos puestos tiene cada buffer. Si un trabajo no usa una etapa, su tiempo ahí es 0.

2. Si todavía no hay mediciones, no inventar una fórmula que «prediga» la máquina. Generar los números con las reglas de la sección V.1 y guardar la semilla, para que otra persona obtenga la misma planta. Si más adelante hay tiempos reales, se sustituyen en el mismo formato. El algoritmo no cambia.

3. Representar cada candidato como una lista de órdenes, sin repetir y sin omitir.

4. Traducir la lista a un horario. Least-load da la máquina y una hora de inicio. Si los buffers son estrechos, el modelo de restricciones mueve esas horas. El makespan es la hora de fin más tardía.

5. Buscar con el genético: 30 listas, ruleta, SX, mutación local con probabilidad 0,3, reemplazo de las 28 mejores, 100 generaciones.

6. Entregar la lista de menor makespan y el horario que sale de decodificarla. Decir que es el mejor hallado por el método, no el óptimo demostrado.

En la exposición, el «problema dado» es la planta de la semilla 2025. El procedimiento es el de arriba. El resultado que se entrega es un conjunto de listas con makespan 83. La campeona inicial es \([4, 5, 3, 0, 7, 1, 6, 2]\). Al cerrar, otra lista del mismo makespan es \([4, 5, 1, 0, 3, 7, 6, 2]\). El peor arranque fue 101.

---

## 9. Guion alineado con las diapositivas

El orden es el de `slides/exposicion.pdf`. Cada bloque cabe en poco más de un minuto si no se leen las tablas. Los gráficos están en el PDF de las diapositivas. Este estudio guarda los números que esos gráficos dibujan, para que el audio y el quiz no dependan de la imagen.

**Portada.** Replicar la tesis para programar una planta. Tesis de Mpourdakos, 2025.

**Qué se hizo con la tesis.** El genético, con población 30, 100 generaciones y probabilidad 0,3, sobre una planta pequeña. La ALNS del repositorio corre sobre la misma planta, partiendo de la mejor lista inicial del genético.

**El problema.** Dos decisiones: orden de las órdenes, y máquina de cada trabajo. Objetivo: makespan.

**Tres reglas de la planta de motores.** Órdenes, viajes y buffers. En paralelo caben tantas piezas como máquinas tenga la etapa.

**Por qué no se busca el horario perfecto.** Con 8 órdenes hay 40.320 listas. Con 50, el factorial tiene 65 cifras. El problema es NP-difícil.

**Los dos métodos de la tesis.** El genético mantiene una población. La ALNS trabaja una sola lista. En la tesis los dos tuvieron el mismo tiempo de cómputo, y la ALNS arrancó en la mejor lista inicial del genético. En esta diapositiva se presentan los métodos. La corrida de la ALNS se enseña más adelante, en la misma planta.

**Parámetros que se respetan.** 30, 100, 0,3, ruleta, dos padres, cruce SX, se conservan 28 y entran 2, fitness \(1/C_{\max}\).

**Lo que la tesis ya había medido.** Las nueve filas. El caso para citar es 50 × 6: 544,66 frente a 604,11. La excepción publicada es 10 × 9.

**Dónde se separa el genético.** Gráfico de porcentajes. Positivo: la ALNS queda por encima del genético. La barra verde es 50 × 6. La barra ámbar es 10 × 9, la única negativa.

**La muestra que sí se corre aquí.** Semilla 2025. 3 etapas, máquinas 2, 3 y 2, 8 órdenes, 16 trabajos. No se vuelven a correr las 27 plantas.

**De la lista al horario.** El cromosoma \([4, 5, 3, 0, 7, 1, 6, 2]\) se decodifica con least-load. En los horarios que se muestran, OR-Tools confirma el makespan.

**Primera generación: la población.** Gráfico de barras. Mejor 83, en dos listas. Peor 101. Media 92,2. La línea azul es esa media.

**Primera generación: la ruleta.** Giros 0,244 y 0,674. Padres con makespan 89 y 87. Probabilidades entre 3,0 % y 3,7 %.

**Primera generación: el cruce SX.** Un hijo baja de 89 a 87 y se detiene. El otro parte de 87 y, como ningún intercambio lo mejora, termina en 89.

**La mutación, cuando el sorteo la llama.** En la generación 1, \(u = 0{,}964\) y no hay mutación. El gráfico es la generación 5: se acepta la distancia 2 y el candidato pasa de 90 a 89.

**Primera generación: el reemplazo.** Salen 99 y 101. Entran 87 y 89. El mejor sigue en 83. La media pasa de 92,2 a 91,4.

**Cien generaciones del genético.** Gráfico de dos curvas. El mejor se queda en 83. La media llega a 83 en la generación 40. Al final hay 6 permutaciones, todas con makespan 83.

**La ALNS, sobre la misma lista.** Seis formas de quitar y cuatro de volver a poner. Si la quita es un bloque, la reconstrucción también. \(r = 0{,}9\). Presupuesto: 400 iteraciones.

**Misma planta, dos métodos.** Cuadro: los dos terminan en 83. Búsqueda cerca de 0,11 s y 0,26 s. La mutación de la generación 5 acepta el paso de 90 a 89. La iteración 3 de la ALNS propone 95 y se rechaza.

**Por qué en esta planta no se separan.** 40.320 listas, menor makespan 83, 332 listas lo alcanzan, y 2 ya estaban en el arranque.

**La muestra, en una figura.** Cinco barras: mejor inicial 83, media inicial 92,2, genético final 83, ALNS final 83, y la iteración 3 rechazada en 95.

**Lectura de los dos casos.** En 50 × 6 el genético baja 604,11 a 544,66 con el mismo tiempo de cómputo. En la semilla 2025 la calidad se empata y el reloj no. Una fila de la tesis no se compara con otra fila.

**Resultado de la comparación.** Tres líneas, y se termina ahí. Tesis, 50 × 6: 544,66 contra 604,11, y el mejor es el genético. Semilla 2025: 83 y 83, y la búsqueda del genético dura menos. Lectura: en la planta de 8 órdenes el mejor horario ya estaba en el arranque. En 50 × 6 eso no ocurre.

Lo que se dice si preguntan, y no está escrito en una diapositiva: no mezclar el 83 de esta planta con el 83,88 de la fila 10 × 3. No decir que se reprodujeron las 27 plantas. No decir que la mutación de la primera generación ocurrió. Los seis pasos para una planta nueva están en la sección 8.

---

## 10. Preguntas que el profesor puede hacer

**¿Por qué no un método exacto?** Porque el problema es NP-difícil y el número de listas crece como el factorial de las órdenes. La tesis lo dice en la sección IV y se apoya en que los modelos enteros del HFFS no pasan de instancias pequeñas.

**¿Esta réplica demuestra otra vez el 8 de 9?** No. Ese resultado es de la tesis, con 27 plantas, tres corridas y la ALNS en el mismo tiempo. Aquí se demuestra que el genético de esa comparación se puede correr, en una planta chica, y se enseña un paso.

**¿Por qué la semilla 2025?** Porque es la semilla del cuaderno de parámetros con el que se armó la demostración, junto con los parámetros que la tesis sí publica: 30, 100 y 0,3. La tesis no imprime el número 2025. Se declara, y la corrida se puede repetir.

**¿La mutación está forzada?** No. En la generación 1, \(u\) sale 0,964 y el operador no actúa, porque el umbral de la tesis es 0,3. La primera mutación de esta misma corrida es la generación 5, con \(u = 0{,}215\).

**¿Qué estaba mal en el código de la tesis?** La rama que debía intercambiar con el vecino de la derecha usa otra vez el de la izquierda. El texto de la tesis pide un intercambio local en un tramo corto. La réplica sigue el texto. En la generación 5 el pivote es la posición 0 y el intercambio aceptado es hacia la derecha. El código publicado, en esa posición, no tiene vecino izquierdo válido y no haría ese cambio.

**¿Por qué OR-Tools y no el solver de la tesis?** Porque `ffs_cp_modules.py` importa CPLEX y DOCplex. Son de IBM y la edición gratuita no sirve para el modelo del repositorio. OR-Tools es gratuito y resuelve el mismo esquema de intervalos. En los cinco horarios certificados devuelve óptimo y el mismo makespan que least-load.

**¿Entonces los buffers no hacen nada?** En esas cinco listas de esta planta, no cambian el makespan. No es una conclusión de la tesis. Los buffers siguen en el modelo, y en otra planta, o en otra lista, pueden frenar.

**¿Por qué el mejor no mejora?** Porque ya en la población inicial hay dos listas en 83, y en 100 generaciones ningún hijo las baja. El elitismo las conserva. Lo que sí baja es la media, de 92,23 a 83: al final las 30 listas valen 83.

**¿Por qué la ruleta eligió padres mediocres?** Porque \(1/C_{\max}\) aplana las notas cuando los makespan son parecidos. Las probabilidades van de 3,0 % a 3,7 %. Casi se elige al azar. El filtro de calidad está en el reemplazo, no en la ruleta.

**¿El segundo hijo del cruce empeora. Eso es un error?** No. SX se detiene solo si mejora. Si ningún intercambio mejora, devuelve la lista ya transformada, y esa lista puede ser peor. En la generación 1 pasó: de 87 a 89. En esa vuelta no hubo mutación que lo corrigiera, porque \(u\) salió 0,964.

**¿Qué es el fitness?** \(1/C_{\max}\). No es el makespan. Si se maximiza el fitness, se está minimizando el makespan.

**¿Se programan trabajos o órdenes?** El cromosoma ordena órdenes. Los trabajos van dentro, en el orden en que los creó el generador. La asignación a máquinas es por trabajo.

**¿Cuántas operaciones van en paralelo?** En cada etapa, como máximo, tantas como máquinas. Aquí 2, 3 y 2. No es un número que el algoritmo optimice. Es un dato de la planta.

**¿De dónde salen los tiempos, se predicen o se midieron?** Ni lo uno ni lo otro en esta muestra. Se sortean con las reglas publicadas. La planta de motores justifica las reglas, no los números. Si hubiera tiempos medidos, entrarían en el mismo formato.

**¿Por qué SX y no el cruce que daba mejor calidad?** Porque LJMPX con MPOBX era mucho más lento. La tesis lo dice en la sección V.3 y sigue con SX. La réplica replica esa decisión.

**¿La ALNS es evolutiva?** No. Es una búsqueda sobre una sola solución. El único evolutivo del documento es el genético.

**¿Qué es la ALNS en una frase?** Quita un trozo de la lista, lo vuelve a poner con uno de varios operadores, y sube el peso de los operadores que están dando mejores listas. A veces acepta una lista peor para no quedarse pegada.

**¿El 475 del caso 30 × 3 es peor planta que el 287 del 50 × 3?** No se puede decir. Son promedios de plantas generadas aparte. Solo se comparan el genético y la ALNS dentro de la misma fila.

**¿El diagrama de Gantt está en la tesis?** No. La tesis publica makespan. Un Gantt, si se muestra, lo dibuja esta réplica a partir del horario certificado.

**¿Se puede cambiar la semilla?** Sí. El notebook lo deja escrito. Cambia la planta y la generación. Los parámetros del genético no cambian. Si la nueva semilla no muta en la primera generación, no hay que fingir que sí: se enseña la generación en la que \(u\) caiga por debajo de 0,3, o se dice con claridad que en esa primera vuelta no hubo mutación.

**¿Qué se entrega como solución del problema?** Listas de makespan 83. La inicial \([4, 5, 3, 0, 7, 1, 6, 2]\) sigue viva al final, y \([4, 5, 1, 0, 3, 7, 6, 2]\) es otra del mismo valor. Es lo mejor hallado en esas 100 generaciones, no una prueba de optimalidad.

---

## 11. Relación con el código publicado, archivo por archivo

Repositorio: https://github.com/HliasMpGH/hffs-optimization-thesis

`instance_generation/instance_generator.py`. Crea las 27 plantas. Etapas 3, 6 y 9. Órdenes 10, 30 y 50. Tres ensayos. Tiempos 2 a 15. Salto con probabilidad 0,2 a partir de la segunda etapa. Máquinas: empieza con una por etapa y reparte un total sorteado entre \(2|S|\) y \(3|S|\), con tope 3. Esta réplica sortea cada etapa por separado, que es la frase de la sección V.1. El resto de las reglas coincide, incluidos los buffers extremos en big-M.

`src/opt/operator/crossover.py`, método `swap`. Es el SX que se replicó.

`src/opt/operator/mutation.py`, método `local_swap`. Es el operador defectuoso. No se copia el defecto.

`src/opt/tuning.py`. Ahí están `num_parents_mating = 2` y `keep_elitism = pop_size - 2`. También el lazo con PyGAD.

`src/util/ffs_assignment.py`. Least-load. La réplica sigue esa lógica: para cada etapa del trabajo, la máquina con menor instante de inicio, sumando el viaje desde la máquina anterior.

`src/util/ffs_cp_modules.py`. Modelo de intervalos con CPLEX. Sustituido por `ajustar_buffers`.

`src/input/`. Casos y configuración de la tesis, incluido el JSON de parámetros del genético. La comparación principal usa población 30, 100 generaciones y probabilidad 0,3. El notebook anterior del grupo ya lo había leído de `input/tests_eaai.json`.

La tesis, en el apéndice, remite a ese repositorio para el código, los casos y los resultados.

---

## 12. Cómo correrlo

En Colab: abrir `AG_HFFS_Colab.ipynb` y ejecutar las celdas en orden. La primera instala OR-Tools. No pide cuenta de IBM ni clave de CPLEX.

En local, desde la carpeta `mejora`, con Python 3 y los paquetes `numpy` y `ortools`:

```python
from hffs_replica import correr
resultado = correr(2025)
print(resultado["historial"][0])
print(resultado["historial"][1])
print(resultado["historial"][-1])
print(resultado["traza"]["mut"])
```

Tiene que salir, en la generación 0, mejor 83 y media cerca de 92,23. En la generación 1, mejor 83 y media cerca de 91,43, y la mutación no aplicada, con \(u\) cerca de 0,964. Al final, mejor 83 y media 83. La primera mutación aplicada está en `resultado["primera_mutacion"]`, generación 5.

Si esos números cambian, no se reescriben las diapositivas a mano sin volver a correr. Se corre otra vez y se mira la traza. El generador de NumPy usado es `default_rng`, que es estable.

---

## 13. Lo que quedó fuera a propósito

El apunte `Analisis_Tesis_HFFS_y_Naderi2014.pdf` no entra en la exposición. Habla de cuatro modelos lineales enteros y de un enjambre de partículas. La tesis cita a Naderi para la definición y para los rangos de los datos. No presenta esos modelos.

La ALNS de las 27 plantas no se vuelve a correr. La de esta carpeta es la de la sección 5.9: la misma semilla y la misma planta del genético. No sustituye las tablas III y V.

Optuna y el ajuste de la sección V.6 quedan fuera. Mejoran un poco al genético en la tesis. La réplica se ata a los parámetros fijos de la comparación, que son los que un profesor puede contrastar con la sección V.2.

Los cruces LJMPX, MPOBX y PUX quedan fuera por la misma razón: la tesis ya los comparó y siguió con SX.

El cuaderno anterior de `calificada3` usa el número 2025 y, además, otro sorteo de máquinas y el azar antiguo de NumPy. Sus cifras de 69 a 65 no son esta corrida. Si se leen como si fueran el resultado de `hffs_replica.py`, la exposición se contradice. La versión que se expone es la de esta carpeta: campeón en 83, media de 92,23 a 83.

---

## 14. Frases para cerrar

Estas tres frases son las de la última diapositiva, titulada «Resultado de la comparación».

En la tesis, el caso que se cita es 50 órdenes por 6 etapas: 544,66 contra 604,11. El mejor es el genético, y los dos métodos tuvieron el mismo tiempo de cómputo. En 8 de las 9 filas el genético es menor. La excepción publicada es 10 × 9.

En la semilla 2025 los dos terminan en 83. La búsqueda del genético dura cerca de 0,11 s y la de la ALNS cerca de 0,26 s. La calidad se empata. El tiempo, no.

En la planta de 8 órdenes el mejor horario ya estaba en el arranque: dos listas de 83, y el menor makespan de las 40.320 listas es 83. En 50 × 6 eso no ocurre. El 83 de esta planta no es el 83,88 de la fila 10 × 3.

---

## 15. Apéndice: las 30 listas de la generación 0

Semilla 2025. Los cromosomas 14 y 17 son los mejores (83). Los padres son el 7 y el 20. Salen el 12 y el 1.

| Id | Makespan | Lista |
|---|---|---|
| 0 | 93 | 0, 2, 7, 1, 4, 5, 6, 3 |
| 1 | 101 | 2, 0, 3, 7, 1, 6, 5, 4 |
| 2 | 93 | 5, 1, 3, 2, 4, 7, 0, 6 |
| 3 | 94 | 0, 7, 2, 3, 1, 6, 4, 5 |
| 4 | 92 | 3, 2, 5, 7, 4, 0, 6, 1 |
| 5 | 93 | 7, 6, 5, 0, 1, 3, 2, 4 |
| 6 | 96 | 6, 2, 0, 3, 1, 5, 4, 7 |
| 7 | 89 | 4, 0, 6, 5, 3, 1, 2, 7 |
| 8 | 95 | 1, 0, 4, 7, 5, 6, 2, 3 |
| 9 | 87 | 4, 7, 3, 6, 1, 5, 0, 2 |
| 10 | 91 | 3, 7, 0, 6, 1, 5, 2, 4 |
| 11 | 87 | 7, 0, 3, 6, 4, 5, 1, 2 |
| 12 | 99 | 2, 7, 0, 6, 5, 3, 1, 4 |
| 13 | 95 | 7, 6, 2, 0, 3, 4, 5, 1 |
| 14 | 83 | 4, 5, 3, 0, 7, 1, 6, 2 |
| 15 | 95 | 3, 6, 7, 1, 5, 4, 2, 0 |
| 16 | 93 | 5, 3, 6, 2, 4, 1, 7, 0 |
| 17 | 83 | 3, 7, 4, 0, 5, 1, 6, 2 |
| 18 | 94 | 4, 0, 1, 5, 2, 6, 7, 3 |
| 19 | 96 | 6, 0, 5, 4, 2, 7, 1, 3 |
| 20 | 87 | 5, 3, 4, 0, 6, 7, 1, 2 |
| 21 | 97 | 5, 7, 4, 2, 6, 0, 1, 3 |
| 22 | 84 | 4, 7, 5, 3, 0, 6, 2, 1 |
| 23 | 93 | 5, 7, 4, 2, 0, 3, 1, 6 |
| 24 | 96 | 4, 2, 1, 0, 6, 3, 5, 7 |
| 25 | 91 | 3, 7, 1, 0, 6, 5, 2, 4 |
| 26 | 95 | 4, 2, 1, 0, 3, 7, 6, 5 |
| 27 | 94 | 3, 0, 7, 4, 2, 1, 6, 5 |
| 28 | 95 | 0, 3, 4, 6, 2, 5, 1, 7 |
| 29 | 86 | 5, 6, 0, 3, 4, 7, 2, 1 |
