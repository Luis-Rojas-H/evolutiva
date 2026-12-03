# Dónde está el sustento de que el proceso converge

La presentación (`presentacion_2.pdf`) explica el cruzamiento por permutación del genético de Mpourdakos (2025). El profesor pidió el sustento de que ese proceso converge y dijo que la respuesta está en el proceeding. Esa frase apunta a un artículo de congreso, no a la tesis.

## Respuesta en una frase

El cálculo está en **Goldberg y Lingle (1985)**, páginas **154–159** del proceeding de la primera ICGA, y la fórmula está en la **página 157**. La tesis de Mpourdakos no contiene esa prueba y ni siquiera cita ese proceeding.

Ese artículo ya está en la diapositiva de referencias de la presentación (la que lista Goldberg 1989, Goldberg y Lingle 1985, Oliver y otros 1987, y la tesis). La diapositiva «¿Por qué funciona?» repite la conclusión del proceeding («los o-esquemas cortos y de orden bajo sobreviven») sin mostrar la cuenta. Eso es lo que falta decir.

---

## La fuente, para abrirla y señalarla

**Goldberg, D. E. y Lingle, R. (1985).** Alleles, loci, and the traveling salesman problem. En J. J. Grefenstette (ed.), *Proceedings of the First International Conference on Genetic Algorithms and Their Applications* (pp. 154–159). Lawrence Erlbaum.

- Ejemplo numérico del PMX (los mismos padres de la diapositiva del PMX): **p. 155**.
- Definición de o-esquema, cuántos hay, y la probabilidad de que sobrevivan al PMX: **p. 157**, sección *Partially-mapped crossover — Power of effect*.
- Corrida en la que el proceso llega al óptimo: **pp. 157–158**, problema del viajante de Karg y Thompson, 10 ciudades. Figura 3: el mejor de la población a lo largo de las generaciones.

PDF del proceeding completo:

<https://gwern.net/doc/reinforcement-learning/model-free/1985-grefenstette-proceedingsofthefirstinternationalconferenceongeneticalgorithmsandtheirapplications.pdf>

En ese PDF el artículo empieza en la página 161 del archivo. La página impresa que hay que citar es la **157**.

El otro proceeding de la diapositiva es Oliver, Smith y Holland (1987), *Proceedings of the Second International Conference on Genetic Algorithms*, pp. 224–230. Compara cómo PMX, OX y CX recorren el espacio de o-esquemas. El cálculo de supervivencia no está ahí. Está en el de 1985.

---

## Qué es un o-esquema, con el ejemplo de la presentación

Un cromosoma de este trabajo es una permutación: cada orden aparece una vez, en un puesto.

Un **esquema** binario es un patrón con huecos. `1**0****` fija el primer bit en 1 y el cuarto en 0. Holland (1975) y el libro de Goldberg (1989, cap. 5) dicen que los esquemas cortos, de pocas posiciones fijas y de fitness alto, se copian más de lo que el cruce los rompe. Eso es el teorema de esquemas. Sirve para cadenas de bits. Un cruce de un punto sobre una permutación produce repetidos y huecos: la diapositiva 5 de la presentación. Por eso el teorema binario no se aplica tal cual.

Goldberg y Lingle definen el análogo para permutaciones y lo llaman **o-esquema** (*ordering schema*, plantilla de posiciones). El comodín es `!`: «cualquier orden que aún no se haya usado».

Ejemplo. El o-esquema

```text
! ! 5 ! 1 ! ! !
```

significa: la orden 5 está en el puesto 3 y la orden 1 está en el puesto 5. El resto da igual, siempre que la lista siga siendo una permutación.

Dos números lo describen:

- **Orden** \(o(s)\): cuántas posiciones están fijas. En el ejemplo, 2.
- **Longitud de definición** \(\delta(s)\): distancia entre la primera y la última posición fija. En el ejemplo, del puesto 3 al 5, así que \(\delta(s) = 2\).

«Corto y de orden bajo» quiere decir: pocas órdenes clavadas en puestos concretos, y esos puestos están cerca. Ese pedazo de horario es el bloque que el cruce debería heredar.

En la página 157 cuentan cuántos o-esquemas existen. Si la permutación tiene longitud \(\ell\), el número con exactamente \(j\) posiciones fijas es el producto de «de cuántas maneras elijo las \(j\) posiciones» por «de cuántas maneras elijo y ordeno \(j\) órdenes en ellas»:

\[
n_{os} = \sum_{j=0}^{\ell} \binom{\ell}{j}\frac{\ell!}{(\ell-j)!}
\]

Cada permutación representa \(2^{\ell}\) o-esquemas (cada subconjunto de sus puestos es un patrón). Una población de \(n\) listas contiene como máximo \(n \cdot 2^{\ell}\). El genético no mira listas sueltas: en cada generación está muestreando muchísimos patrones de posición a la vez. A eso lo llaman paralelismo implícito, y el proceeding dice que el PMX lo conserva también para el orden, no solo para los bits.

---

## La cuenta de la página 157

El PMX elige dos cortes. El tramo entre los cortes es la *mapping section*, de longitud \(k\). Ese tramo de un padre se copia al hijo y los repetidos se resuelven con swaps. El ejemplo de la página 155 es el de la diapositiva:

```text
A  = 9 8 4 | 5 6 7 | 1 3 2 10
B  = 8 7 1 | 2 3 10 | 9 5 4 6
A' = 9 8 4 | 2 3 10 | 1 6 5 7
```

Un o-esquema, al pasar por ese operador, cae en uno de tres casos que no se solapan:

- **W**: el patrón cabe entero dentro del tramo copiado.
- **O**: el patrón queda entero fuera del tramo.
- **C**: un corte parte el patrón.

La probabilidad de sobrevivir es la ley de la probabilidad total:

\[
P(S) = P(S\mid W)\,P(W) + P(S\mid O)\,P(O) + P(S\mid C)\,P(C)
\]

El paper dice que sobrevivir a un corte es muy poco probable, \(P(S\mid C) \approx 0\), y lo desprecia. Para una cadena larga la estimación que imprimen (p. 157) es:

\[
P(S) = \frac{k - \delta(s) + 1}{\ell} + \frac{\ell - k - \delta(s) + 1}{\ell}\left(1 - \frac{k+1}{\ell}\right)
\]

Léela solo cuando los dos numeradores son positivos, es decir cuando el patrón cabe dentro del tramo (\(k \ge \delta\)) y también cabe fuera (\(\ell - k \ge \delta\)). Si no cabe, ese caso tiene probabilidad 0 y la fórmula ya no es una probabilidad.

Qué dice cada término:

1. El primero es grande cuando el tramo copiado es largo comparado con el patrón (\(k\) grande frente a \(\delta\)). Un patrón corto cabe dentro de lo que se copia entero. El paper: «when the cut length is large with respect to the defining length, relatively short defining length schemata survive with high probability».
2. El segundo es grande cuando el tramo es corto: \(1 - (k+1)/\ell\) se acerca a 1. Un tramo corto hace pocos swaps, así que es difícil que un swap desplace una posición fija que estaba fuera. El paper: «a small cut length dictates a small probability of interruption due to swapping».

Las dos vías juntas dejan pasar los patrones cortos. El paper cierra el párrafo así, en sustancia: los o-esquemas cortos y de orden bajo atraviesan el PMX, y un plan reproductivo normal (la ruleta) puede muestrear esos bloques casi a la tasa óptima. El PMX permite el mismo paralelismo implícito para el orden que el cruce simple permite para los alelos.

### Un número, para ver que «corto» no es un adjetivo

Longitud \(\ell = 10\), como el ejemplo del paper. Tramo \(k = 3\), como los cortes 4 y 6.

Patrón corto, una sola posición fija, \(\delta = 0\):

\[
P(S) = \frac{3-0+1}{10} + \frac{10-3-0+1}{10}\left(1-\frac{4}{10}\right) = 0{,}40 + 0{,}48 = 0{,}88
\]

Patrón más largo, \(\delta = 2\):

\[
P(S) = \frac{3-2+1}{10} + \frac{10-3-2+1}{10}\left(1-\frac{4}{10}\right) = 0{,}20 + 0{,}36 = 0{,}56
\]

El patrón corto sobrevive el cruce cerca de 9 de cada 10 veces. El más largo, cerca de 6 de cada 10. Esa es la frase de la diapositiva, ahora con la ecuación de la página 157.

La ruleta hace el resto. Si el patrón está en listas de fitness alto, esas listas se eligen más. Como el cruce no lo rompe casi siempre, el patrón se vuelve más frecuente. La población se concentra. Eso es lo que en este proceeding llaman que el proceso converge.

---

## La corrida del proceeding, que es la evidencia de convergencia

No se quedan en la fórmula. Páginas 157–158: viajante de 10 ciudades de Karg y Thompson.

- Cromosoma: permutación. Fijan la ciudad 1 al inicio, así que hay \(9!\) tours. El problema es NP-completo; lo dicen en esa misma página.
- Selección: ruleta. Fitness \(f_i = c_{\max} - c_i\) (el costo más alto de la población menos el costo de la lista). Menor costo, mayor nota. Es el mismo papel que \(1/C_{\max}\) en la presentación.
- Cruce: PMX, probabilidad 0,6.
- Población: 200, elegida para que los o-esquemas de orden 2 estén bien representados. Escriben que eso pide un tamaño proporcional a \(n(n-1)\), del orden de \(n^2\).
- 20 generaciones. Cada generación evalúa unos \(0{,}6 \times 200 = 120\) hijos.

Resultado, copiado del paper:

- Corrida 1 llega al óptimo conocido: tour `1-2-3-4-5-10-9-8-6-7`, costo **378**.
- Corrida 2 se queda en un tour casi óptimo: `1-2-3-10-9-5-4-6-8-7`, costo **381**. Dicen que solo corrieron 20 generaciones y que aún había diversidad, así que esa corrida todavía podía mejorar.
- La figura 3 es el mejor de la población generación a generación. Es la curva de convergencia.

Frase útil del propio texto: la corrida 2 «converges on a very near-optimal tour». Usan la palabra converger para esa curva del mejor, no para un teorema de óptimo global en todo problema.

---

## Qué tiene que ver eso con el SX que sí corremos

El operador de la tesis no es el PMX. Es el **Swap Crossover (SX)** de Guan, Chen, Gan, Zou, Ding, Zhang, Liu y Ouyang (2023), *Journal of Industrial Information Integration*, 36, 100514. Mpourdakos lo cita como referencia [8], sección IV.1.4.

El SX hace swaps para acercar un padre al otro y **se detiene en el primer swap que mejora** al padre del que partió. La presentación lo resume como «los swaps del PMX, más una parada».

Conviene separar tres niveles, porque el profesor va a mezclarlos si no lo hacemos nosotros:

| Qué | Dónde está probado | Qué queda demostrado |
|---|---|---|
| Un patrón corto de posiciones sobrevive al PMX con alta probabilidad, y con ruleta esos patrones se concentran | Goldberg y Lingle (1985), p. 157 | El cruce por permutación no es un cruce de un punto disfrazado. Hereda bloques. En el TSP de 10 ciudades el mejor llega al óptimo o a 3 unidades de él |
| El SX conserva mucha información de los padres y, en el HFFS de la tesis, queda entre calidad y tiempo | Guan y otros (2023); tesis, sección IV.1.4 y tablas de la sección V | Medición. No es una probabilidad de supervivencia |
| En el código, el mejor no puede salir: se quedan 28 y entran 2 (`keep_elitism = pop_size - 2`) | Repositorio de la tesis, `tuning.py`; diapositiva de la configuración | El mejor \(C_{\max}\) de la generación \(t+1\) es menor o igual que el de la \(t\). Una sucesión que no empeora y está acotada por abajo (el makespan no baja de 0) se estabiliza. Por eso la curva del mejor baja y luego se aplana |

El elitismo es el motivo operativo de que **nuestra** curva no vuelva a subir. El proceeding es el motivo de que el cruce que produce esa bajada tenga derecho a existir: sin un operador que conserve posiciones, la ruleta estaría premiando listas que el cruce destruye.

El SX se detiene antes que un PMX completo. Rompe menos puestos del padre de partida. La idea de «el bloque bueno sobrevive» es más fuerte para ese padre, no más débil. Lo que el SX hace menos es mezclar un tramo entero del otro padre. Por eso explota más y explora menos, y por eso en la tesis queda en el medio: mejor que el cruce uniforme, peor y mucho más rápido que LJMPX–MPOBX.

---

## Lo que la tesis sí dice, y no es esta prueba

Mpourdakos no cita a Goldberg ni a Lingle. Sobre convergencia dice otra cosa, y hay que conocerla para no contradecir la tesis delante del profesor:

- En la revisión (cerca de las referencias [18] y [24]) escribe que el enfoque evolutivo puede **converger temprano** y caer en óptimos locales.
- En IV.1.5 escribe que si solo hay cruce no entra información nueva y se corre el riesgo de convergencia temprana. Por eso existe la mutación (local swap de Guan y otros).
- En V, al mirar el SX, el número de generaciones hasta el mejor **sube** con el tamaño del problema. Lo leen como señal de que el riesgo de convergencia temprana no crece con el tamaño. Es una lectura de las tablas, no una demostración.

«Converger» en la tesis significa «la población se estanca». A veces es bueno (ya encontró un buen horario) y a veces es el defecto que la mutación y la ALNS tratan de evitar. No es el cálculo de la página 157.

---

## Lo que no se le dice al profesor

No decir: «la tesis demuestra que el algoritmo converge al óptimo». No lo demuestra. El HFFS es NP-difícil y la tesis lo trata con una metaheurística precisamente porque no busca el óptimo por un método exacto.

No decir: «el teorema de esquemas binario ya prueba el SX». El teorema de Holland es para bits y cruce de un punto. En una permutación ese cruce es inválido. El análogo que corresponde es el de o-esquemas, y está en el proceeding de 1985.

No decir: «con probabilidad 1 llegamos al makespan mínimo». Eso es otro teorema, el de Rudolph (1994), *Convergence analysis of canonical genetic algorithms*, *IEEE Transactions on Neural Networks*, 5(1), 96–101. No es un proceeding, así que no es «el proceeding» que pidió. Además nuestras condiciones no son las de ese teorema:

- Rudolph prueba que el genético canónico **no** converge al óptimo global: la mutación puede echar al mejor.
- Prueba que **sí** converge al óptimo con probabilidad 1 si se guarda el mejor **y** la mutación puede transformar cualquier lista en cualquier otra (la cadena de Markov es irreducible).
- Nuestro elitismo cumple la primera mitad: el mejor se guarda.
- Nuestra mutación no cumple la segunda. El local swap solo se acepta si el \(C_{\max}\) baja, y solo mira vecinos a distancia 1, 2 o 3. Si ninguna vecina mejora, ese individuo no se mueve. El algoritmo puede quedarse en un óptimo local. La propia tesis lo advierte.

Lo correcto es más chico y más sólido: el mejor hace una sucesión monótona, así que se estabiliza; los bloques cortos de la permutación sobreviven al cruce de la familia PMX con la probabilidad de la página 157; el SX hereda ese mecanismo de swaps y se corta al mejorar; nada de eso certifica el mínimo global del HFFS.

---

## Cómo decirlo, en voz, cerca de un minuto

> Profesor, el sustento no está en la tesis de Mpourdakos. Él no cita este resultado. Está en el proceeding que ya teníamos en las referencias: Goldberg y Lingle, 1985, *Proceedings of the First International Conference on Genetic Algorithms*, páginas 154 a 159. La cuenta está en la página 157.
>
> Nosotros no usamos un cruce de un punto. El cromosoma es una permutación de órdenes, y ese cruce la rompe. El proceeding define el patrón que sí tiene sentido en una permutación: el o-esquema, unas pocas órdenes fijas en puestos concretos. Y calcula la probabilidad de que ese patrón sobreviva al PMX:
>
> \[
> P(S) = \frac{k-\delta+1}{\ell} + \frac{\ell-k-\delta+1}{\ell}\left(1-\frac{k+1}{\ell}\right)
> \]
>
> Con el ejemplo de longitud 10 y un tramo de 3, un patrón de una sola posición sobrevive con probabilidad cerca de 0,88, y uno más largo baja a cerca de 0,56. Por eso dijimos que los patrones cortos sobreviven. Junto con la ruleta, que copia más las listas buenas, esos bloques se concentran. En el mismo artículo lo corren en el viajante de 10 ciudades, con ruleta y PMX: una corrida llega al óptimo conocido, costo 378, y la otra a 381. La figura 3 es la curva del mejor.
>
> El operador que ejecuta la tesis es el SX de Guan y otros, 2023, no el PMX completo. El SX es la misma operación de swap y se detiene en el primer swap que mejora al padre. Al detenerse, rompe menos posiciones del padre de partida, así que la supervivencia del bloque es, si cabe, mayor. La fórmula escrita es la del PMX; para el SX la tesis solo reporta tiempos y RPD.
>
> En nuestra corrida, además, el código guarda los 28 mejores. El mejor \(C_{\max}\) no puede subir. Por eso la curva baja y se aplana: es una sucesión monótona y acotada. Eso no afirma que 65, o el makespan de la tesis, sea el mínimo global. La tesis, en la sección IV.1.5, dice lo contrario como advertencia: sin mutación el genético puede estancarse en un óptimo local. La mutación nuestra solo acepta mejoras locales, así que ese estancamiento sigue siendo posible.

Si pregunta «¿y el otro proceeding?»:

> Oliver, Smith y Holland, 1987, páginas 224 a 230 del segundo ICGA, comparan PMX, OX y CX según qué o-esquemas conservan. El cálculo de la probabilidad está en el de 1985, página 157.

Si pregunta «¿entonces converge al óptimo?»:

> Converge la curva del mejor, porque el elitismo no lo deja empeorar, y el cruce está hecho para no destruir los bloques cortos. Llegar al óptimo global con probabilidad 1 exigiría, por Rudolph 1994, una mutación que pueda alcanzar cualquier permutación. La nuestra no puede: solo acepta un swap vecino si mejora. Por eso podemos decir que el proceso se estabiliza, y no que el horario final es el mínimo del HFFS.
