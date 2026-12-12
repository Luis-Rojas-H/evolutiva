# Estudio y preguntas — calificada 5

Reporte: *Algoritmo genético con representación por permutación para minimizar el makespan en un flow-shop híbrido flexible.*

Autores: Edy Saul Serrano Arostegui, Germain Ronald Choquechambi Quispe, Luis Antonio Rojas Huaroc.

Para estudiar, en este orden:

1. `dialogo (2).md` — lo que se dice, persona por persona.
2. `expo_reporte (1).pdf` — las 19 diapositivas.
3. `reporte_tecnico.pdf` — las cifras y las frases que el profesor puede contrastar.
4. Este archivo — los números que no se mezclan y las respuestas de después.

La exposición dura unos 20 minutos: persona 1 (introducción y problema), persona 2 (representación y operadores), persona 3 (convergencia, resultados y cierre). En las diapositivas los nombres van en ese orden: Edy, Germain, Luis. Las preguntas son al final, sobre todo el trabajo.

---

## Qué es el trabajo, en cuatro frases

Replicamos el algoritmo genético de Mpourdakos (2025). Cada solución es un orden de pedidos, una permutación, y el objetivo es el makespan, \(C_{\max}\). El cruzamiento es el SX, la mutación es Local Swap, la selección es ruleta y se conservan los 28 mejores de 30 durante 100 generaciones. Como la mutación no cumple las condiciones de Rudolph (1994), no prometemos el óptimo global: medimos, en una instancia pequeña cuyo óptimo exacto es 66, qué fracción de 30 corridas lo alcanza.

---

## Reparto

**Persona 1.** Planta de motores, HFFS, \(C_{\max}\), NP-difícil, \(10!\), \(30!\) y \(50!\). Antecedentes: Naderi et al. (2014), Holland (1975), Goldberg y Lingle (1985), Sioud et al. (2013), Guan et al. (2023), Rudolph (1994), tesis frente a ALNS. Tres objetivos: operadores, sustento, convergencia en probabilidad.

**Persona 2.** Cromosoma = permutación. Decodificación por máquina de menor carga. Fitness \(1/C_{\max}\). Por qué falla el cruce de un punto. PMX, la errata del artículo, OX y CX. Por qué la tesis elige SX. Cómo para el SX. Local Swap y los dos detalles del código. Ruleta y elitismo 28 + 2.

**Persona 3.** Cuatro piezas de la convergencia: o-esquemas (p. 157), monotonía del elitismo, Rudolph, y la estimación tipo Montecarlo. Implementación sin CPLEX. Tabla de 9 tamaños. Curva de escalones. 30 corridas contra el óptimo 66. Conclusiones y limitaciones.

---

## Números que hay que soltar sin mirar

| Dato | Valor |
|---|---|
| \(10!\), \(30!\), \(50!\) | 3 628 800; \(\approx 2{,}65\times 10^{32}\) (33 cifras); \(\approx 3{,}04\times 10^{64}\) (65 cifras) |
| Población, generaciones, padres, elitismo | 30, 100, 1 par, se quedan 28 |
| Fitness | \(1/C_{\max}\) |
| Probabilidad de mutación | la tesis dice 0,3; en el código queda 0,5 |
| Instancia del óptimo exacto | 3 etapas, 10 pedidos, variante 0: `S_3-Ord_10-I_0` |
| Cromosoma del Gantt | `42 44 21 36 16 31 48 35 43 25`, \(C_{\max}=66\) |
| Óptimo exacto | \(C^\*=66\), solo 315 permutaciones (0,009 %) |
| Makespan medio de una permutación al azar | 77 |
| Corridas | \(R=30\), unas 1450 evaluaciones cada una (0,04 % del espacio) |
| Arranque de esas 30 | el mejor de cada población inicial está entre 68 y 72; promedio 70,6 |
| Generación 47 | todavía nadie ha tocado el 66 |
| Generación 50 | 7 % en el óptimo |
| Generación 100 | promedio 66,6; desviación 0,7; 57 % en el óptimo (17 de 30); 87 % a una unidad (26 de 30) |
| Error estándar del 57 % | 9 puntos. Para bajarlo a 5 puntos harían falta unas 100 corridas |
| Las que no entran en «a una unidad» | se quedan en 68. Son 4 de 30 |
| Fórmula, \(\ell=10\), \(k=3\) | \(\delta=0\to 0{,}88\); \(\delta=1\to 0{,}72\); \(\delta=2\to 0{,}56\) |
| Cuello de botella 3×30 | una máquina en la etapa 1 suma 493; al azar sale entre 500 y 527; la población inicial ya tenía 500 |
| Tiempo de las 27 instancias | unos 75 s, sin el ajuste de buffers |
| Tesis contra nuestra, 3×10, una curva | tesis 71→67 (con CPLEX); nuestra 70→67 (sin buffers) |

### La tabla de tres corridas (variante 0, sin buffers)

No es el experimento de las 30 corridas. Son tres pasadas por tamaño.

| Etapas × pedidos | Tres corridas | Mejor | Generación del mejor |
|---|---|---|---|
| 3×10 | 68, 67, 68 | 67 | 64 |
| 3×30 | 500, 500, 500 | 500 | 1 |
| 3×50 | 285, 287, 286 | 285 | 82 |
| 6×10 | 107, 109, 108 | 107 | 72 |
| 6×30 | 408, 414, 408 | 408 | 81 |
| 6×50 | 572, 572, 576 | 572 | 92 |
| 9×10 | 179, 183, 180 | 179 | 88 |
| 9×30 | 417, 410, 406 | 406 | 67 |
| 9×50 | 728, 726, 723 | 723 | 58 |

En ocho tamaños el mejor aparece entre las generaciones 58 y 92. La excepción es 3×30.

---

## Tres cifras que no se mezclan

1. **67** es el mejor de las tres corridas de la tabla en 3×10, hallado en la generación 64. También es donde termina la curva comparada con la tesis (70→67).
2. **66** es el óptimo exacto, el del Gantt y el blanco de las 30 corridas. El 57 % y el 87 % salen de ahí, no de la tabla.
3. **500** no es un fallo. Es la cota de una etapa con una sola máquina.

La figura de escalones grafica la **aptitud** \(1/C_{\max}\). Si el eje es la aptitud, los escalones suben. El makespan baja. El elitismo impide que el mejor empeore.

Nuestros \(C_{\max}\) no se comparan número a número con los de la tesis: la tesis ajusta buffers con CPLEX y esta réplica no. Lo comparable es la forma de la curva.

---

## El argumento de convergencia, seguido

1. **O-esquemas** (Goldberg y Lingle, 1985, pp. 156–157). Un o-esquema fija algunos pedidos en puestos y deja el resto libre. Ejemplo: `! ! 5 ! 1 ! ! !`, pedido 5 en el puesto 3 y pedido 1 en el puesto 5. La longitud de definición \(\delta\) es la distancia entre la primera y la última posición fija: aquí \(\delta=2\). Cada permutación de longitud \(\ell\) pertenece a \(2^\ell\) o-esquemas.

   \[
   P(S)\approx\frac{k-\delta+1}{\ell}+\frac{\ell-k-\delta+1}{\ell}\left(1-\frac{k+1}{\ell}\right)
   \]

   El primer término: el patrón cae dentro del tramo copiado. El segundo: cae fuera y los intercambios no lo tocan. Si un corte lo parte, se desprecia. Los bloques cortos sobreviven y la ruleta los copia más si están en listas buenas. Es el análogo, para permutaciones, del teorema de esquemas. La fórmula es del **PMX**. El SX no tiene una fórmula publicada; solo hace intercambios y, además, se detiene cuando el hijo mejora.

2. **Elitismo.** \(X_g\) es el menor \(C_{\max}\) de la generación \(g\). El mejor está entre los 28 que se quedan, así que \(X_{g+1}\le X_g\). La sucesión no crece y no puede bajar del óptimo. El espacio es finito, así que en cada corrida se estabiliza en algún \(X_\infty\ge C^\*\).

3. **Rudolph (1994).** El genético canónico, sin guardar al mejor, no converge al óptimo global. La versión que sí guarda al mejor converge al óptimo con probabilidad 1 **si** la mutación puede llevar cualquier individuo a cualquier otro. Local Swap no puede: solo acepta un intercambio si mejora, solo mira a la izquierda y nunca mueve la primera posición.

4. **Convergencia en probabilidad.** \(p_g=P(X_g-C^\*\le\varepsilon)\). Se estima con \(R\) corridas:

   \[
   \hat p_g=\frac1R\sum_{r=1}^{R}\mathbf{1}\{X_g^{(r)}-C^\*\le\varepsilon\},
   \qquad
   \mathrm{EE}=\sqrt{\hat p_g(1-\hat p_g)/R}
   \]

   Con \(\hat p=0{,}57\) y \(R=30\), el error estándar es \(\sqrt{0{,}57\times 0{,}43/30}\approx 0{,}09\). Ross (2013), capítulo 8.

---

## Operadores, con el ejemplo que hay que poder escribir

Cruce de un punto, corte después del tercer gen:

```text
A    9 8 4 | 5 6 7 1 3 2 10
B    8 7 1 | 2 3 10 9 5 4 6
Hijo 8 7 1 | 5 6 7 1 3 2 10
```

El 7 y el 1 se repiten. Faltan el 4 y el 9. No es un programa.

PMX, mismos padres, parejas \(5\leftrightarrow 2\), \(6\leftrightarrow 3\), \(7\leftrightarrow 10\):

```text
A'  9 8 4 2 3 10 1 6 5 7
B'  8 10 1 5 6 7 9 2 4 3
```

Solo hay intercambios, así que sigue siendo una permutación. El artículo imprime B' terminando en 4, 6. Es una errata. El hijo correcto termina en 4, 3.

SX: el hijo nace como copia de A y, donde no coincide con B, intercambia. Se evalúa y se detiene en el primer intercambio que mejora a A. Si ninguno mejora, el hijo termina siendo B. En el ejemplo de la diapositiva, A es `[1 2 4 5 3]` con 34, B es `[1 4 3 2 5]` con 33, y el hijo para en 32.

Local Swap: posición al azar, distancias 1, 2 y 3, y el intercambio se queda solo si la aptitud sube. En el código ambas ramas usan \(k-i\): solo hay vecinos a la izquierda y el primer puesto no se mueve. PyGAD no aplica `mutation_probability` a una mutación escrita por el usuario, así que la probabilidad efectiva es 0,5.

---

## Preguntas, con la respuesta corta

Decir la respuesta y parar. Si piden más, la segunda frase está ahí para eso.

### Problema

**¿Qué deciden y qué minimizan?**
El orden de entrada de los pedidos. Minimizamos el makespan, el instante en que termina el último trabajo.

**¿Qué es un HFFS?**
Etapas en serie, máquinas iguales en paralelo, y un trabajo puede saltarse una etapa. No vuelve atrás.

**¿Por qué no un método exacto?**
Es NP-difícil. Con 10 pedidos hay 3 628 800 órdenes; con 30, un número de 33 cifras. Naderi et al. (2014) muestran que el exacto no escala, y por eso se usa una metaheurística.

**¿De dónde salen los datos?**
De las 27 instancias de la tesis: 3, 6 o 9 etapas, por 10, 30 o 50 pedidos, por tres variantes. Tiempos de proceso entre 2 y 15, máquinas por etapa entre 1 y 3, 20 % de saltar una etapa. Esos rangos vienen de Naderi.

**¿Qué aportan los buffers y el transporte?**
El transporte depende de la distancia entre máquinas. El buffer es el espacio de espera, de capacidad 1 o 2. Si está lleno, la pieza bloquea la máquina. En nuestra corrida el buffer no entra en la aptitud.

**¿Por qué importa en la planta?**
Un makespan menor entrega antes, libera máquinas y baja el inventario en proceso.

### Representación y operadores

**¿Qué es el cromosoma?**
Una permutación de pedidos: el orden en que entran a la etapa 1. Los trabajos de un pedido van juntos en esa lista.

**¿Cómo se pasa de la lista al horario?**
En cada etapa el trabajo va a la máquina que puede terminarlo antes, sumando el viaje desde la máquina anterior. La aptitud es \(1/C_{\max}\).

**¿Por qué toda permutación es válida?**
Porque la decodificación siempre arma un programa. El requisito es que el operador devuelva una permutación. El cruce de un punto no lo hace.

**Muéstreme que el cruce de un punto falla.**
Con los padres de Goldberg y Lingle y un corte tras el tercer gen, el hijo es `8 7 1 5 6 7 1 3 2 10`. El 7 y el 1 se repiten y faltan el 4 y el 9.

**¿Qué hace el PMX?**
Copia un tramo y resuelve los repetidos intercambiando parejas. Con el tramo `5 6 7` contra `2 3 10`, las parejas son 5↔2, 6↔3 y 7↔10. Como solo hay swaps, el hijo es una permutación.

**¿OX y CX?**
Están en Goldberg (1989), capítulo 5. OX conserva el orden relativo. CX conserva ciclos de posiciones. La tesis no los usa en la comparación final.

**¿Por qué SX y no el cruce de Sioud, que daba mejor calidad?**
LJMPX–MPOBX fue el de mejor calidad y hasta 35 veces más lento. PUX fue el más rápido y el peor. SX quedó en el medio y la tesis lo fijó para el resto.

**¿En qué se diferencia el SX del PMX?**
Los dos solo intercambian. El PMX cruza un tramo elegido al azar. El SX camina hacia el otro padre y se detiene en el primer swap que mejora. Si ninguno mejora, el hijo queda igual a B. Es un cruce guiado por la aptitud. La fórmula de supervivencia está publicada para el PMX, no para el SX.

**¿La mutación puede empeorar a un individuo?**
No. Local Swap solo acepta el intercambio si la aptitud sube. Por eso también puede quedarse quieta.

**¿La probabilidad de mutación es 0,3?**
Eso dice la tesis. En el código, PyGAD no aplica esa probabilidad a una mutación definida por el usuario, y la probabilidad efectiva es 0,5. Además el bucle solo mira vecinos a la izquierda.

**¿Qué es la ruleta aquí?**
\(p_i=f_i/\sum f_k\). Como el fitness es \(1/C_{\max}\) y los makespan se parecen, las probabilidades quedan cercanas. La presión fuerte la pone el elitismo, no la ruleta.

**¿El hijo peor puede entrar?**
Sí. Entran los dos hijos y salen los dos peores. El mejor de los 28 no sale. Por eso el mejor makespan no sube, aunque un hijo sea malo.

### Convergencia

**¿Dónde está el sustento?**
En Goldberg y Lingle (1985), proceeding de la primera ICGA, páginas 154 a 159. La definición del o-esquema está en la 156 y la probabilidad en la 157. No está en la tesis.

**¿Qué es un o-esquema?**
Una plantilla de posiciones. `! ! 5 ! 1 ! ! !` fija el pedido 5 en el puesto 3 y el pedido 1 en el puesto 5. \(\delta=2\) es la distancia entre esas posiciones. Orden bajo quiere decir pocas posiciones fijas.

**¿Por qué sobreviven los cortos?**
Con longitud 10 y un tramo de 3, un patrón de longitud 0 sobrevive con probabilidad 0,88 y uno de longitud 2 con 0,56. La ruleta copia más las listas donde esos bloques están en un buen makespan.

**¿Eso prueba que llegamos al óptimo?**
No. Prueba que los bloques cortos atraviesan el PMX. El óptimo global es otro teorema.

**¿Qué dice Rudolph?**
Que guardar al mejor no basta. Hace falta que la mutación pueda transformar cualquier permutación en cualquier otra. Si eso se cumple, la probabilidad de tener el óptimo tiende a 1. Si no, el canónico ni siquiera conserva el mejor.

**¿Nosotros cumplimos Rudolph?**
Cumplimos el elitismo. No cumplimos la mutación: Local Swap solo acepta mejoras, solo mira a la izquierda y no mueve el primer puesto. Por eso podemos estancarnos en un óptimo local.

**¿Entonces qué convergencia sí afirmamos?**
Dos cosas. El mejor de una corrida no empeora y, como el espacio es finito, se estabiliza. Y la probabilidad de estar a lo más a \(\varepsilon\) del óptimo crece con las generaciones. Esa probabilidad la estimamos, no la demostramos igual a 1.

**¿Cómo estiman esa probabilidad?**
Como Montecarlo. Treinta corridas independientes. \(\hat p\) es la fracción que cumple \(X_g-C^\*\le\varepsilon\). El error estándar es \(\sqrt{\hat p(1-\hat p)/R}\). Con 0,57 y 30 corridas da 9 puntos. Ross, capítulo 8.

**¿Por qué 30 corridas y no 100?**
Con 30 el error estándar del 57 % es 9 puntos. El propio reporte dice que, para dejarlo en 5 puntos, harían falta unas 100. Es una limitación, y por eso la recomendación de parar según el error estándar.

**¿El 57 % puede ser 50 %?**
La estimación es 57 % con un error de 9 puntos. No afirmamos el porcentaje como un valor exacto de la población de corridas. Afirmamos que la proporción crece: 0 % antes de la generación 47, 7 % en la 50 y 57 % en la 100.

**¿Qué es el paralelismo implícito?**
Cada permutación de longitud \(\ell\) representa \(2^\ell\) o-esquemas. Al evaluar la población se están viendo muchos patrones de posición a la vez.

### Resultados

**¿Llegan al óptimo?**
En 3×10, el óptimo exacto es 66 y solo 315 de las 3 628 800 permutaciones lo alcanzan. A la generación 100 lo tiene el 57 % de las 30 corridas, 17 de 30, tras mirar unas 1450 permutaciones por corrida, el 0,04 % del espacio. A una unidad llega el 87 %, 26 de 30. Las otras 4 se quedan en 68.

**¿Por qué el mejor inicial ya está en 70 y no en 77?**
77 es el makespan medio de una permutación al azar. El arranque que graficamos es el mejor de 30 permutaciones, y ese mínimo cae entre 68 y 72, con promedio 70,6.

**En la tabla de 3×10 el mejor es 67, no 66. ¿Cuál es?**
Las dos cifras son de experimentos distintos. La tabla son tres corridas y su mejor es 67, en la generación 64. El 66 es el óptimo de la enumeración completa y el blanco de las 30 corridas. El cromosoma del Gantt también da 66.

**¿Por qué en 3×30 no mejora?**
La etapa 1 tiene una sola máquina y acumula 493 unidades. Ningún orden baja de esa carga. Al azar sale entre 500 y 527, y la población inicial ya tenía un 500. No es un fallo del genético. La tesis también encuentra ahí el mejor muy temprano.

**¿En los tamaños grandes ya terminó de mejorar?**
No lo sabemos. En 50 pedidos el mejor apareció cerca del final, entre las generaciones 58 y 92. Más generaciones podrían bajar el makespan. No hay óptimo exacto con qué compararlos.

**¿Ganan a la ALNS?**
Eso lo reporta la tesis: mejor makespan en la mayoría de tamaños, y más lento. Este reporte no vuelve a correr la ALNS.

**¿Su curva y la de la tesis coinciden?**
En forma, sí: escalones, porque el mejor no empeora. En una corrida de 3×10 la tesis pasa de 71 a 67 con CPLEX y la nuestra de 70 a 67 sin buffers. El valor absoluto no es el mismo problema.

**¿Cuánto tarda?**
Las 27 instancias, sin CPLEX, corren en unos 75 segundos.

### Código y límites

**¿Qué cambiaron del código de la tesis?**
Una cosa a propósito: la aptitud usa el makespan de la máquina de menor carga, sin el ajuste de buffers, porque la edición gratuita de CPLEX no admite ese modelo. Representación, operadores y parámetros se dejaron como están.

**¿Esos makespan son los de la tesis?**
No. Sin buffers no son directamente comparables.

**¿Qué más no coincide con el texto de la tesis?**
La mutación solo prueba vecinos a la izquierda, así que la primera posición nunca se mueve, y su probabilidad efectiva es 0,5, no 0,3.

**¿Qué recomiendan?**
Una mutación que pueda alcanzar cualquier permutación, más generaciones en las instancias grandes, la licencia académica de CPLEX y un criterio de parada por error estándar.

**¿El SX hereda la fórmula de la página 157?**
No está escrita para el SX. El SX hereda el mecanismo: solo intercambia, así que no fabrica repetidos, y además corta cuando el hijo mejora. La probabilidad numérica que citamos es la del PMX.

---

## Si pide la cuenta del error estándar

\[
\sqrt{\frac{0{,}57\times 0{,}43}{30}}=\sqrt{0{,}00817}\approx 0{,}090
\]

Nueve puntos porcentuales. Para un error de 5 puntos, en el caso más ancho (\(p\approx 0{,}5\)), \(R\approx 0{,}25/0{,}05^2=100\).

## Si pide la cuenta de \(P(S)\)

\(\ell=10\), \(k=3\), \(\delta=0\):

\[
\frac{3-0+1}{10}+\frac{10-3-0+1}{10}\left(1-\frac{4}{10}\right)=0{,}40+0{,}48=0{,}88
\]

\(\delta=2\):

\[
\frac{3-2+1}{10}+\frac{10-3-2+1}{10}\times 0{,}6=0{,}20+0{,}36=0{,}56
\]

La fórmula se lee cuando los dos numeradores son positivos: el patrón cabe dentro del tramo y también cabe fuera.
