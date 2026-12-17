# Dónde estudiar

Una tesis, tres prácticas. Cada práctica usa unos archivos y unas cifras. La cifra de una no se usa en la otra.

La tesis es Ilias Mpourdakos (2025), *A Comparison Between Metaheuristics in Production Scheduling Optimization*, Athens University of Economics and Business, director Ioannis Mourtos. Código: [HliasMpGH/hffs-optimization-thesis](https://github.com/HliasMpGH/hffs-optimization-thesis).

| Práctica | Qué se presenta | Dónde está en este repo |
|---|---|---|
| Presentación 2 | El cruzamiento por permutación: por qué el de un punto falla, qué es el PMX y por qué la tesis elige el SX | [presentacion_2.pdf](../presentacion_2.pdf) |
| Calificada 3 | La tesis completa y una réplica en una planta chica, semilla 2025 | [calificada3/mejora](../calificada3/mejora/README.md) |
| Calificada 5 | El reporte técnico: representación, operadores, convergencia y 30 corridas contra el óptimo exacto | [calificada5/estudio_y_preguntas.md](../calificada5/estudio_y_preguntas.md) |

---

## 1. Presentación 2 — el operador

Se estudia el paper, no la corrida de la planta.

**Paper.** David E. Goldberg y Robert Lingle (1985), *Alleles, loci, and the traveling salesman problem*, en J. J. Grefenstette (ed.), *Proceedings of the First International Conference on Genetic Algorithms and Their Applications*, pp. 154–159.

- En el repo: [1985-grefenstette-proceedingsofthefirstinternationalconferenceongeneticalgorithmsandtheirapplications.pdf](../1985-grefenstette-proceedingsofthefirstinternationalconferenceongeneticalgorithmsandtheirapplications.pdf). El artículo empieza en la página impresa 154. El ejemplo del PMX está en la 155. La probabilidad de supervivencia del o-esquema está en la 157.
- Copia en línea: [PDF del proceeding](https://gwern.net/doc/reinforcement-learning/model-free/1985-grefenstette-proceedingsofthefirstinternationalconferenceongeneticalgorithmsandtheirapplications.pdf).

**Qué leer ahí.**

1. Página 155: padres `9 8 4 5 6 7 1 3 2 10` y `8 7 1 2 3 10 9 5 4 6`, tramo de mapeo, swaps. El segundo hijo del artículo termina mal impreso; el correcto termina en `4 3`.
2. Páginas 156–157: o-esquema, longitud de definición \(\delta\), y

\[
P(S)\approx\frac{k-\delta+1}{\ell}+\frac{\ell-k-\delta+1}{\ell}\left(1-\frac{k+1}{\ell}\right)
\]

Con \(\ell=10\) y \(k=3\): \(\delta=0\) da 0,88 y \(\delta=2\) da 0,56.

3. Páginas 157–158: viajante de 10 ciudades, ruleta y PMX. Una corrida llega al costo 378 y la otra a 381.

**Libro, para OX y CX.** David E. Goldberg (1989), *Genetic Algorithms in Search, Optimization, and Machine Learning*, Addison-Wesley, capítulo 5, pp. 166–179. El PDF está en [Semana7/Goldberg_Genetic_Algorithms_in_Search.pdf](../Semana7/Goldberg_Genetic_Algorithms_in_Search.pdf). Es un escaneo, sin texto seleccionable.

**Cómo entra la tesis.** El SX no está en el proceeding de 1985. Lo propone Guan et al. (2023) y la tesis lo elige porque queda entre calidad y tiempo. La explicación hablada de ese puente está en [calificada3/sustento_convergencia.md](../calificada3/sustento_convergencia.md).

**Diapositivas.** [presentacion_2.pdf](../presentacion_2.pdf), 23 páginas. La de referencias es la 19.

---

## 2. Calificada 3 — la tesis y la réplica de la semilla 2025

**Tesis, en el repo.** [calificada3/Mpourdakos_2025_A_Comparison_Between_Metaheuristics_in_Production_Scheduling_Optimization.pdf](../calificada3/Mpourdakos_2025_A_Comparison_Between_Metaheuristics_in_Production_Scheduling_Optimization.pdf).

| Sección de la tesis | Para qué |
|---|---|
| III.1 y III.2 | HFFS, pedidos, transporte, buffers, \(C_{\max}\) |
| III.3 y IV.1 | Decodificación least-load y el modelo de buffers |
| IV.1.4 | Los cuatro cruces. El SX es el de Guan et al. (2023) |
| IV.1.5 | Mutación local swap, y el aviso de convergencia temprana |
| IV.2 | ALNS. Ropke y Pisinger (2006) es la versión adaptativa; Shaw (1997) es la LNS |
| V.1 | Cómo se generan las 27 instancias, a partir de Naderi et al. (2014) |
| V.2 | Población 30, 100 generaciones, probabilidad de mutación 0,3 |
| Tablas III y V | Genético contra ALNS. La fila para citar es 50 pedidos por 6 etapas: 544,66 frente a 604,11 |

**Papers que la tesis usa y que hay que poder nombrar.**

- Naderi, Gohari y Yazdani (2014). Hybrid flexible flowshop problems: models and solution methods. *Applied Mathematical Modelling*, 38(24), 5767–5780. De aquí salen los rangos: etapas en {3, 6, 9}, máquinas por etapa entre 1 y 3, proceso entre 2 y 15, probabilidad 0,2 de saltar una etapa.
- Guan, Chen, Gan, Zou, Ding, Zhang, Liu y Ouyang (2023). Hybrid flow-shop scheduling in collaborative manufacturing with a multi-crossover-operator genetic algorithm. *Journal of Industrial Information Integration*, 36, 100514. [doi:10.1016/j.jii.2023.100514](https://doi.org/10.1016/j.jii.2023.100514). De aquí salen el SX y el local swap.
- Sioud, Gravel y Gagné (2013). A genetic algorithm for solving a hybrid flexible flowshop with sequence dependent setup times. *IEEE CEC*, 2512–2516. De aquí salen LJMPX y MPOBX, los cruces más precisos y más lentos.
- Vatikiotis, Mpourdakos, Papathanasiou y Mourtos (2024). Makespan minimisation in hybrid flexible flowshops with buffers and machine-dependent transportation times. En *Advances in Production Management Systems*, pp. 258–273. Springer. El modelo de buffers.
- Gad (2024). PyGAD. *Multimedia Tools and Applications*, 83(20), 58029–58042.

**Código que sí se lee.** [calificada3/mejora/hffs_replica.py](../calificada3/mejora/hffs_replica.py).

- Parámetros de la tesis: `POP_SIZE = 30`, `P_MUT = 0.3`, `G_MAX = 100`.
- La planta de la demo: `N_STAGES = 3`, `N_ORDERS = 8`, `SEED = 2025`. La tesis no publica esa semilla.
- El docstring de las primeras 30 líneas dice qué se copia del repositorio y qué se cambia: buffers con OR-Tools, y la mutación sí mira a la derecha.
- Cuadernos: [AG_HFFS_Colab.ipynb](../calificada3/mejora/AG_HFFS_Colab.ipynb) y [AG_HFFS_Colab_Didactico.ipynb](../calificada3/mejora/AG_HFFS_Colab_Didactico.ipynb).
- Guía de esas cifras: [estudio_replica_y_exposicion.md](../calificada3/mejora/estudio_replica_y_exposicion.md). El PDF hermano es el que ya se usó en NotebookLM.
- Guion de la persona 2, decodificación: [calificada3/exponer/guion_persona2.md](../calificada3/exponer/guion_persona2.md).

**Cifras de esta práctica, y solo de esta.** Semilla 2025: 8 órdenes, 3 etapas, máquinas 2, 3 y 2. Los dos métodos terminan en 83. El genético tarda cerca de 0,11 s y la ALNS cerca de 0,26 s. El 83 ya es el menor makespan de las 40 320 listas bajo least-load. En la generación 1 no hay mutación porque \(u=0{,}964\). La primera mutación real es la generación 5, de 90 a 89.

**No usar aquí.** El cuaderno [AG_HFFS_Colab Tesis.ipynb](../calificada3/AG_HFFS_Colab%20Tesis.ipynb) es una corrida anterior: baja de 69 a 65. No es la semilla 2025 ni el reporte de la calificada 5.

---

## 3. Calificada 5 — el reporte que se defiende

**Leer en este orden.**

1. [calificada5/dialogo (2).md](../calificada5/dialogo%20(2).md) — lo que dice cada persona.
2. [calificada5/expo_reporte (1).pdf](../calificada5/expo_reporte%20(1).pdf) — 19 diapositivas.
3. [calificada5/reporte_tecnico.pdf](../calificada5/reporte_tecnico.pdf) — las cifras.
4. [calificada5/estudio_y_preguntas.md](../calificada5/estudio_y_preguntas.md) — respuestas cortas para el final.

**Qué código es el de este reporte.** El de la tesis, en Python con PyGAD. El único cambio declarado es la aptitud: \(C_{\max}\) de la máquina de menor carga, sin el ajuste de buffers, porque la edición gratuita de CPLEX no admite el modelo. En el código de la tesis la mutación solo mira a la izquierda y la probabilidad efectiva es 0,5, no el 0,3 del texto. Eso está en la sección 3.2 del reporte.

Esa corrida no es `hffs_replica.py`. Ese archivo es la calificada 3: corrige la mutación, usa OR-Tools y la planta de 8 órdenes.

**Cifras de esta práctica, y solo de esta.** Instancia `S_3-Ord_10-I_0`. Óptimo exacto \(C^\*=66\), en 315 de las 3 628 800 permutaciones. Treinta corridas. A la generación 100, el 57 % está en 66 (17 de 30, error estándar de 9 puntos) y el 87 % queda a una unidad. Cada corrida mira unas 1450 permutaciones, el 0,04 % del espacio. En la tabla de tres corridas, el mejor de 3×10 es 67, no 66: es otro experimento. En 3×30 el 500 no baja porque la etapa 1 tiene una sola máquina y suma 493.

**Teoría que este reporte añade a la presentación 2.**

- Elitismo: \(X_{g+1}\le X_g\). El mejor no empeora.
- Günter Rudolph (1994), Convergence analysis of canonical genetic algorithms, *IEEE Transactions on Neural Networks*, 5(1), 96–101. [PDF](https://ls11-www.cs.tu-dortmund.de/people/rudolph/publications/papers/TNN5.1.pdf). Guardar al mejor no alcanza: la mutación tiene que poder llevar cualquier permutación a cualquier otra. Local Swap no puede.
- Sheldon M. Ross (2013), *Simulation*, 5.ª ed., Academic Press, capítulo 8. El libro está en [Semana2/[Sheldon_M._Ross]_Simulacion(BookZZ.org) - copia.pdf](../Semana2/%5BSheldon_M._Ross%5D_Simulacion(BookZZ.org)%20-%20copia.pdf). La práctica de clase está en [Semana2/Semana 02_Monte Carlo_.txt](../Semana2/Semana%2002_Monte%20Carlo_.txt). De aquí sale \(\hat p\) y el error estándar \(\sqrt{\hat p(1-\hat p)/R}\).

La cuenta ya hecha: \(\sqrt{0{,}57\times 0{,}43/30}\approx 0{,}09\). Para un error de 5 puntos harían falta unas 100 corridas.

---

## 4. Teoría de clase, por si la pregunta sale del curso y no del reporte

| Tema | Archivo | Para qué sirve en la exposición |
|---|---|---|
| Genético de clase: `select`, cruce, mutación, fitness | [Semana5/script_GA basico.txt](../Semana5/script_GA%20basico.txt) | Ver el esquema canónico. El de la tesis cambia la codificación a permutación |
| Ruleta y cruce del laboratorio | [2doLabDirigido_CS521_.pdf](../2doLabDirigido_CS521_.pdf) | La ruleta es la misma idea: probabilidad proporcional a la aptitud |
| Esquemas de Holland, en el libro de Goldberg | [Semana7/Goldberg_Genetic_Algorithms_in_Search.pdf](../Semana7/Goldberg_Genetic_Algorithms_in_Search.pdf) | El o-esquema es la extensión a permutaciones. El teorema binario no se aplica a un orden de pedidos |
| Guía del parcial | [Semana7/GUIA_ESTUDIO_PARCIAL_CC521.md](../Semana7/GUIA_ESTUDIO_PARCIAL_CC521.md) | Montecarlo, transformada inversa, aceptación-rechazo y el genético de clase |
| Mapa del sustento, escrito para el profesor | [calificada3/sustento_convergencia.md](../calificada3/sustento_convergencia.md) | Página 157, la fórmula y lo que no se afirma |

Holland (1975), *Adaptation in Natural and Artificial Systems*, University of Michigan Press, es el origen del teorema de esquemas para bits. No hay PDF de ese libro en el repo. Para permutaciones se cita el proceeding de 1985, no el teorema binario.

---

## Orden de una sesión de estudio

1. Veinte minutos de teoría: proceeding, páginas 155 y 157, y la sección 3.3 del reporte.
2. Veinte minutos de código: el docstring y los operadores de `hffs_replica.py`, y después el párrafo de la sección 3.2 del reporte que describe el código de PyGAD.
3. Diez minutos de cifras, en voz, separando 83 (calificada 3), 66 y 67 (calificada 5) y 69 a 65 (cuaderno viejo, no se expone).
4. Las preguntas de [estudio_y_preguntas.md](../calificada5/estudio_y_preguntas.md), sin mirar la respuesta.
