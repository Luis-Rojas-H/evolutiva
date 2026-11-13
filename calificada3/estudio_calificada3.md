# Estudio de la calificada 3

Hilo único: la tesis de Mpourdakos (2025) compara un algoritmo genético con una ALNS para programar una planta tipo Hybrid Flexible Flow-shop. La calificada explica esa comparación y, además, corre el genético en una planta chica creada por el grupo (semilla 2025), generación por generación.

Lo que se expone sale de tres archivos:

- `Mpourdakos_2025_A_Comparison_Between_Metaheuristics_in_Production_Scheduling_Optimization.pdf`: la tesis.
- `guion_exposicion.md` y `exposicion_slides (1).pdf`: lo que se dice y lo que se muestra.
- `AG_HFFS_Colab Tesis.ipynb`: la réplica. Las secciones 0 a 5 se bastan solas. La sección 6, opcional, compara con el repositorio original.

`Analisis_Tesis_HFFS_y_Naderi2014.pdf` no entra. Es un apunte sobre los modelos MILP y el PSO de Naderi (2014). La exposición no presenta eso.

---

## 1. El hilo, de principio a fin

1. Hay que armar el horario de una planta por etapas para que el último trabajo termine lo antes posible. Ese tiempo se llama makespan, o \(C_{\max}\).
2. La planta de la tesis añade tres reglas de una fábrica de motores: los trabajos van en órdenes de cliente, hay viaje entre máquinas y hay poco espacio de espera (buffer) delante y detrás de cada máquina.
3. Probar todos los órdenes es imposible. Con 8 órdenes ya hay \(8! = 40\,320\) listas. Con 50 órdenes el número tiene 65 cifras. Por eso se usa una metaheurística.
4. La tesis prueba dos, el mismo tiempo de computadora. El genético trabaja con muchas listas. La ALNS trabaja con una sola: le quita un trozo y lo rearma. El genético deja un \(C_{\max}\) menor en 8 de 9 tamaños (tablas III y V). La ALNS llega antes a su mejor lista y luego se estanca.
5. El grupo no vuelve a correr esos 27 casos. Arma una planta pequeña (3 etapas, 8 órdenes, semilla 2025) y enseña una generación del genético, y después las 100.
6. En esa planta, la población inicial va de 69 a 87. Tras una generación la media baja de 77,57 a 76,87 y el mejor sigue en 69. Tras 100 generaciones el mejor baja de 69 a 65.

Ese es el cierre que hay que poder decir sin las diapositivas.

---

## 2. Qué es de la tesis y qué es del grupo

| Pieza | De dónde sale |
|---|---|
| Definición del HFFS, órdenes, transporte, buffers, objetivo \(C_{\max}\) | Tesis, secciones III.1 y III.2 |
| Por qué no un método exacto | Tesis, sección IV: el problema es NP-difícil |
| Genético con permutación de órdenes, fitness \(1/C_{\max}\), ruleta, cruce SX, mutación local swap, población 30, 100 generaciones, \(P_m = 0{,}3\) | Tesis, secciones IV.1 y V.2, más el repositorio para el detalle del reemplazo |
| Tablas 8 de 9, tiempos 60,9 s frente a 27,7 s, cruce SX elegido por estar en el medio | Tesis, tablas II, III y V |
| ALNS como el otro método | Tesis, sección IV.2. En la exposición solo se resume |
| Planta de 8 órdenes, semilla 2025, Gantt, una generación con los giros 0,341 y 0,122, bajada de 69 a 65 | Notebook del grupo. No está en la tesis |
| OR-Tools en lugar de IBM CP Optimizer, y el comentario sobre el error de la mutación | Hallazgos del grupo al leer el repositorio |

La tesis no numera tres hipótesis. El guion las arma para hablar: (1) con el mismo tiempo el genético obtiene menor \(C_{\max}\); (2) la ALNS llega antes y se estanca; (3) el cruce decide calidad contra tiempo, y afinar parámetros mejora un poco. Las tres se apoyan en las secciones V.3, V.5 y V.6. Conviene decir «la tesis muestra», no «la tesis enuncia estas hipótesis».

---

## 3. Los datos

La tesis no mide la fábrica. En la sección V.1 genera 27 casos: etapas en \(\{3, 6, 9\}\), órdenes en \(\{10, 30, 50\}\), tres versiones de cada combinación. Tiempos de proceso entre 2 y 15, máquinas por etapa entre 1 y 3, probabilidad 0,2 de saltarse una etapa. Esos rangos vienen de Naderi (2014), la referencia [11]. El autor añade órdenes, buffers y transporte. Esos 27 casos no se vuelven a calcular en la calificada: solo se citan sus resultados.

La planta que sí se simula la crea `generar_instancia(2025, 3, 8)`:

- Cada orden tiene entre 1 y 3 trabajos. Con esta semilla salen 16 trabajos y 8 máquinas, repartidas 3, 2 y 3.
- La etapa 1 no se salta. En las siguientes, el tiempo sale 0 (se salta) con probabilidad 0,2.
- El viaje es un entero entre 1 y 4, multiplicado por la distancia entre etapas.
- El buffer de entrada de la etapa 1 y el de salida de la última etapa quedan sin límite. El resto sale entre 1 y 2.

La semilla fija el azar. Con 2025, cualquiera obtiene la misma planta y, si recorre el notebook en orden, la misma primera generación.

Una diferencia con el texto de la tesis: allí cada etapa sortea sus máquinas por separado, \(U(1, 3)\). El notebook reparte un total de máquinas entre \(2|S|\) y \(3|S|\), con tope de 3 por etapa. El notebook dice que eso copia `instance_generator.py` del repositorio, no el párrafo V.1 al pie de la letra. En la exposición basta decir «las reglas del generador, con semilla 2025». No hace falta presentar las 27 instancias como si fueran esta planta de 8 órdenes.

---

## 4. Cómo se pasa de una lista a un horario

Un cromosoma es el orden de las órdenes. Ejemplo del notebook: `[0, 1, 2, 3, 4, 5, 6, 7]` da \(C_{\max} = 76\).

Dos pasos:

1. **Least-load** (`ffs_assignment`). Recorre las órdenes en el orden del cromosoma y, dentro de cada orden, sus trabajos. En cada etapa manda el trabajo a la máquina donde puede empezar antes, sumando el viaje desde la máquina anterior. Las máquinas de una etapa son iguales en tiempo de proceso; lo que cambia es cuál está libre y cuánto se tarda en llegar.
2. **Buffers** (`ffs_wip`). Un modelo de programación con restricciones mueve inicios y fines para que nadie ocupe más puestos de espera de los que hay, y para que una máquina no procese dos trabajos a la vez. Minimiza \(C_{\max}\).

El fitness es \(1/C_{\max}\). Menor makespan, mayor nota.

Los trabajos de una orden van seguidos en la lista. Eso no obliga a que uno espere a que el otro termine: si hay dos máquinas libres, pueden avanzar a la vez. «Van juntos» quiere decir que no se mezclan con otra orden en el cromosoma.

---

## 5. El genético que sí se explica

No tiene otro nombre. Es el esquema general, con estas piezas, que son las de la comparación contra la ALNS:

| Pieza | Qué se usa |
|---|---|
| Población | 30 permutaciones al azar |
| Selección | Ruleta: probabilidad = fitness / suma de fitness. Salen 2 padres |
| Cruce | SX. El hijo empieza como copia de un padre y se va pareciendo al otro por intercambios. Se detiene en el primer intercambio que mejora al padre del que partió. Se hacen dos hijos, uno en cada dirección |
| Mutación | Con probabilidad 0,3 se muta uno de los dos hijos. Intercambio local: solo se acepta si el \(C_{\max}\) baja |
| Reemplazo | Se conservan los 28 mejores y entran los 2 hijos, aunque un hijo sea peor |
| Parada | 100 generaciones |

Población, generaciones y \(P_m\) están en la sección V.2 de la tesis. El reemplazo de exactamente 28 + 2 no está escrito en la tesis: está en el repositorio (`keep_elitism = pop_size - 2`, archivo `opt/tuning.py`). El guion lo mete en «parámetros de la tesis». Al hablar, es más fiel decir que el tamaño y las generaciones son de la tesis, y que el reemplazo es el del código publicado.

La ruleta de esta corrida casi no distingue. Las probabilidades van de 2,96 % a 3,73 % porque \(1/C_{\max}\) aplana notas que están entre 69 y 87. Por eso los giros 0,341 y 0,122 caen en los cromosomas 10 y 3, con \(C_{\max}\) 81 y 86, peores que la media 77,57. El avance no lo asegura la ruleta: lo asegura quedarse con los 28 mejores.

### Cruce SX

```python
def cruce_sx(p1, p2, traza=None):
    hijo = np.array(p1).copy()
    ref = fitness(hijo)
    for i in range(len(hijo)):
        if hijo[i] == p2[i]:
            continue
        j = int(np.where(hijo == p2[i])[0][0])
        hijo[i], hijo[j] = hijo[j], hijo[i]
        if fitness(hijo) > ref:
            return hijo
    return hijo
```

En la generación 1 el hijo que parte del cromosoma 10 (81) baja a 80 al tercer intercambio y se detiene. El que parte del cromosoma 3 (86) baja a 72 al segundo intercambio. Ese 72 es mejor que los dos padres y que la media.

### Una generación y las cien

Salen los cromosomas 3 (86) y 7 (87). Entran los hijos con 80 y 72. La media pasa de 77,57 a 76,87. El mejor se queda en 69 porque en esa vuelta solo cambiaron 2 de 30 listas.

Al repetir el ciclo 100 veces, el mejor baja de 69 a 65 (un 5,8 %). El Gantt de 65, de 69 y de 87 lo dibuja el grupo. La tesis solo publica el \(C_{\max}\), no esos diagramas.

La sección 6 corre el genético original del repositorio (`pygad`) sobre la misma planta, cambiando solo el solver de buffers. En la corrida que cita el guion llega a 66, frente a 65 de la réplica (1,5 %). El propio notebook avisa que `pygad` lleva otro azar, así que el cromosoma final puede cambiar de una ejecución a otra. El 65 contra 66 es el resultado de esa pasada, no una constante del método.

---

## 6. Lo que no cuadra, y por qué no aporta

Estas piezas están en el material. No hay que defenderlas como parte de la solución. Explicarlas solo si preguntan.

### 6.1 La mutación nunca mira a la derecha

En `mutacion_local_swap`, las dos ramas intercambian con `k - i`:

```python
for i in range(1, 4):
    if k - i > 0:
        t = swap(m, k, k - i)          # vecino izquierdo
        ...
    if k + i < o.shape[0]:
        t = swap(m, k, k - i)          # dice mirar a la derecha, pero usa otra vez k - i
```

Si el gen elegido es la posición 2, el vecino derecho sería la posición 3, 4 o 5. El código vuelve a probar la 1. Además, `k - i > 0` deja fuera el índice 0, y si `k` es 0 la segunda rama hace `swap(0, -i)`, que en NumPy envuelve al final del arreglo. El notebook lo copia del repositorio y lo marca en la traza como `"k+i (usa k-i)"`.

No aporta al desarrollo. El genético se explica con la ruleta, el cruce SX y el reemplazo. Este fallo no es una decisión de diseño de la tesis: es un error del código publicado. En la generación que se expone ni siquiera se muta (`u = 0,949`, mayor que 0,3). El ejemplo que baja de 80 a 77 fuerza \(P_m = 1\) para enseñar el operador. No ocurrió en esa generación. Contarlo como resultado de la simulación mezcla el ejemplo con la corrida.

### 6.2 «Las mismas reglas de la tesis» para las máquinas

El texto V.1 sortea las máquinas de cada etapa por separado. El generador del notebook reparte un total. Para 3 etapas el total queda entre 6 y 9, así que esta planta (3, 2 y 3) no es un sorteo independiente \(U(1, 3)\). No cambia el relato de la simulación, pero no se puede decir que la planta de 8 órdenes es una de las 27 de la tesis. Esas tienen 10, 30 o 50 órdenes.

### 6.3 El modelo de buffers no es el de la tesis, línea por línea

La tesis remite el modelo de buffers a Vatikiotis, Mpourdakos y otros (2024). El repositorio lo resuelve con IBM CP Optimizer. El notebook lo reescribe en OR-Tools porque la edición gratuita de IBM rechaza el tamaño. Hasta ahí, el cambio es práctico y está bien contado.

El objetivo del notebook no es solo el \(C_{\max}\). Minimiza `cmax * 100000 + suma de finales`, para que el horario quede compacto, y corta el solver a 10 segundos. El grupo afirma que el término extra no cambia el \(C_{\max}\). Aunque sea cierto, ese segundo término y el límite de tiempo no están en la tesis. No explican el algoritmo. Si el solver se queda en una solución factible y no en la óptima, el \(C_{\max}\) de un cromosoma puede ser solo una cota. La frase del guion «los buffers casi no influyen» sale de esta planta y de este solver. No es un resultado de la tesis, donde los buffers sí forman parte del problema.

### 6.4 Comparar filas de la tabla 8 de 9 entre sí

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

Cada fila es el promedio de tres plantas distintas y tres corridas. Se compara dentro de la fila. El 30 × 3 (475) no «tarda más» que el 50 × 3 (287): son sorteos distintos. Usar esa comparación no aporta y se sale del experimento.

Tampoco mezclar el 69 y el 65 de la semilla 2025 con esos promedios. Una unidad es el tiempo de la planta generada por el grupo. La otra es el promedio de la tesis. Los segundos (60,9 frente a 27,7) son tiempo de computadora, no makespan.

### 6.5 Lo que sobra si el tiempo aprieta

- La ALNS no se replica. Basta la diferencia: una población que se cruza, frente a una sola lista que se rompe y se rearma, y el resultado 8 de 9.
- Naderi (2014) solo justifica de dónde salen los rangos 2–15, 1–3 máquinas y el 20 % de salto. Sus cuatro MILP y su PSO no se usan.
- Instalar `docplex` y `cplex` en la sección 6 no aporta: el solver que corre es OR-Tools.
- El diagrama de Gantt ayuda a ver el 69, el 87 y el 65. No es un resultado de la tesis.

---

## 7. Frases listas para cerrar

El problema es decidir el orden de las órdenes y la máquina de cada trabajo, con viajes y espacios de espera, para minimizar el makespan.

El método evolutivo es un genético de permutaciones: 30 listas, ruleta, cruce SX, intercambio local con probabilidad 0,3 y 100 generaciones. Está escrito en Python. La réplica usa OR-Tools para los buffers.

La tesis encuentra que ese genético gana en calidad en 8 de 9 tamaños, con el mismo tiempo que la ALNS. En la planta propia, de semilla 2025, el mejor horario pasa de 69 a 65.

En la práctica, el genético conviene cuando el horario debe ser el más corto y se puede calcular con antelación. La ALNS conviene cuando hacen falta muchos planes rápido.
