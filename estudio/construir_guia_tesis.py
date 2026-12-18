"""Guía de estudio en español de la tesis de Mpourdakos (2025).

No es una traducción. Parafrasea el argumento y copia las cifras publicadas
para poder estudiarlas. La fuente sigue siendo el PDF de la tesis.
"""

from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm, mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    CondPageBreak,
    KeepTogether,
    ListFlowable,
    ListItem,
    PageBreak,
    Paragraph,
    Preformatted,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

pdfmetrics.registerFont(TTFont("Body", r"C:\Windows\Fonts\arial.ttf"))
pdfmetrics.registerFont(TTFont("Body-Bold", r"C:\Windows\Fonts\arialbd.ttf"))
pdfmetrics.registerFont(TTFont("Body-Italic", r"C:\Windows\Fonts\ariali.ttf"))

OUT = Path(__file__).resolve().parent / "guia_estudio_tesis_mpourdakos.pdf"

INK = colors.HexColor("#1c1917")
MUTED = colors.HexColor("#57534e")
RULE = colors.HexColor("#d6d3d1")
HEAD = colors.HexColor("#1e3a5f")
HEAD_BG = colors.HexColor("#1e3a5f")
ZEBRA = colors.HexColor("#f5f5f4")
NOTE_BG = colors.HexColor("#fef3c7")
NOTE_INK = colors.HexColor("#78350f")


def styles():
    base = getSampleStyleSheet()
    base.add(ParagraphStyle(
        "CoverKicker", fontName="Body", fontSize=9, textColor=HEAD,
        tracking=1.2, spaceAfter=8,
    ))
    base.add(ParagraphStyle(
        "CoverTitle", fontName="Body-Bold", fontSize=18, leading=23,
        textColor=INK, spaceAfter=8,
    ))
    base.add(ParagraphStyle(
        "CoverSub", fontName="Body", fontSize=11, leading=15,
        textColor=MUTED, spaceAfter=6,
    ))
    base.add(ParagraphStyle(
        "H1", fontName="Body-Bold", fontSize=13, leading=17,
        textColor=HEAD, spaceBefore=14, spaceAfter=6,
    ))
    base.add(ParagraphStyle(
        "H2", fontName="Body-Bold", fontSize=11, leading=14,
        textColor=INK, spaceBefore=10, spaceAfter=4,
    ))
    base.add(ParagraphStyle(
        "BodyJust", fontName="Body", fontSize=9.5, leading=13,
        textColor=INK, alignment=TA_JUSTIFY, spaceAfter=6,
    ))
    base.add(ParagraphStyle(
        "Note", fontName="Body", fontSize=8.5, leading=11.5,
        textColor=NOTE_INK, alignment=TA_LEFT, spaceAfter=0,
    ))
    base.add(ParagraphStyle(
        "Caption", fontName="Body-Italic", fontSize=8, leading=11,
        textColor=MUTED, spaceBefore=2, spaceAfter=8,
    ))
    base.add(ParagraphStyle(
        "Cell", fontName="Body", fontSize=7, leading=9, textColor=INK,
    ))
    base.add(ParagraphStyle(
        "CellHead", fontName="Body-Bold", fontSize=7, leading=9,
        textColor=colors.white,
    ))
    base.add(ParagraphStyle(
        "Footer", fontName="Body", fontSize=8, textColor=MUTED,
    ))
    return base


S = styles()


def p(text, style="BodyJust"):
    return Paragraph(text, S[style])


def h1(text):
    return Paragraph(text, S["H1"])


def h2(text):
    return Paragraph(text, S["H2"])


def note(text):
    data = [[Paragraph(text, S["Note"])]]
    box = Table(data, colWidths=[16.2 * cm])
    box.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), NOTE_BG),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
        ("BOX", (0, 0), (-1, -1), 0.4, colors.HexColor("#f59e0b")),
    ]))
    return KeepTogether([Spacer(1, 4), box, Spacer(1, 8)])


def bullets(items):
    flow = []
    for item in items:
        flow.append(ListItem(Paragraph(item, S["BodyJust"]), leftIndent=8))
    return ListFlowable(
        flow, bulletType="bullet", start="•", leftIndent=14,
        bulletFontName="Body", bulletFontSize=9, spaceBefore=2, spaceAfter=6,
    )


def table(header, rows, col_widths):
    head = [Paragraph(c, S["CellHead"]) for c in header]
    body = [[Paragraph(str(c), S["Cell"]) for c in row] for row in rows]
    data = [head] + body
    tbl = Table(data, colWidths=col_widths, repeatRows=1)
    style_cmds = [
        ("BACKGROUND", (0, 0), (-1, 0), HEAD_BG),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Body-Bold"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 3),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
        ("GRID", (0, 0), (-1, -1), 0.3, RULE),
        ("ALIGN", (1, 1), (-1, -1), "RIGHT"),
    ]
    for i in range(1, len(data)):
        if i % 2 == 0:
            style_cmds.append(("BACKGROUND", (0, i), (-1, i), ZEBRA))
    tbl.setStyle(TableStyle(style_cmds))
    return tbl


def footer(canvas, doc):
    canvas.saveState()
    canvas.setStrokeColor(RULE)
    canvas.setLineWidth(0.4)
    canvas.line(1.8 * cm, 1.35 * cm, A4[0] - 1.8 * cm, 1.35 * cm)
    canvas.setFont("Body", 8)
    canvas.setFillColor(MUTED)
    canvas.drawString(1.8 * cm, 0.9 * cm, "Guía de estudio. No es una traducción de la tesis.")
    canvas.drawRightString(A4[0] - 1.8 * cm, 0.9 * cm, str(doc.page))
    canvas.restoreState()


def build():
    story = []
    story.append(Paragraph("GUÍA DE ESTUDIO", S["CoverKicker"]))
    story.append(Paragraph(
        "Tesis de Mpourdakos (2025), dicha para estudiar",
        S["CoverTitle"],
    ))
    story.append(Paragraph(
        "Ilias Mpourdakos. A Comparison Between Metaheuristics in Production "
        "Scheduling Optimization. Athens University of Economics and Business, 2025. "
        "Director: Ioannis Mourtos.",
        S["CoverSub"],
    ))
    story.append(Spacer(1, 6))
    story.append(note(
        "Este PDF no es una traducción de la tesis ni la sustituye. El argumento "
        "está parafraseado en español. Las cifras de las tablas son las publicadas "
        "en el original, copiadas para poder estudiarlas. Si una frase de aquí y "
        "una frase de la tesis no coinciden palabra por palabra, manda la tesis."
    ))
    story.append(p(
        "El trabajo compara dos metaheurísticas para programar una planta tipo "
        "flow-shop híbrido flexible: un algoritmo genético y una búsqueda adaptativa "
        "de vecindario grande (ALNS). El objetivo es el makespan, el instante en que "
        "termina el último trabajo. La planta añade tres rasgos de una fábrica de "
        "motores: los trabajos van en pedidos, hay viaje entre máquinas y hay "
        "espacios de espera de capacidad limitada."
    ))
    story.append(p(
        "Código publicado por el autor: "
        "https://github.com/HliasMpGH/hffs-optimization-thesis. "
        "El detalle del modelo de buffers no está desarrollado en la tesis; "
        "remite a Vatikiotis, Mpourdakos, Papathanasiou y Mourtos (2024)."
    ))

    story.append(h1("1. De qué problema parte"))
    story.append(p(
        "La introducción usa el flow-shop de permutación como escalón, no como "
        "el problema que se resuelve. En ese problema, de Johnson (1954), todos "
        "los trabajos pasan por las mismas máquinas y en el mismo orden. El horario "
        "es una secuencia de arranque. El tiempo total de esa secuencia es el makespan."
    ))
    story.append(p(
        "Después distingue, por la forma de procesar: una sola máquina; flow-shop, "
        "si todos recorren las máquinas en el mismo orden; flow-shop de permutación, "
        "si además se conserva ese orden; job-shop, si cada trabajo puede tener su "
        "propia ruta. El caso de la tesis está un peldaño más allá. Hay etapas en "
        "serie. Cada etapa tiene un conjunto de máquinas. Un trabajo no tiene que "
        "visitar todas las etapas. En cada etapa se asigna como máximo a una máquina, "
        "y una máquina no procesa dos trabajos a la vez. A eso lo llama Hybrid "
        "Flexible Flow-shop, siguiendo a Naderi, Gohari y Yazdani (2014)."
    ))
    story.append(p(
        "El objetivo habitual en esta literatura, y el de la tesis, es minimizar "
        "el makespan. La tesis dice que va a evaluar métodos de forma numérica "
        "sobre ese problema, con restricciones propias del caso, y anuncia el orden "
        "del documento: revisión (II), problema (III), métodos (IV), experimentos "
        "(V), conclusiones (VI) y trabajo futuro (VII)."
    ))

    story.append(h1("2. Qué recoge de la literatura"))
    story.append(p(
        "El capítulo II no elige todavía el algoritmo. Recorre el campo en cuatro "
        "bloques. Primero, los métodos exactos: programación lineal entera mixta "
        "y programación con restricciones. Naderi y coautores proponen cuatro "
        "modelos enteros para el flow-shop híbrido flexible y, como no escalan, "
        "pasan a una metaheurística. Segundo, metaheurísticas de flow-shop: "
        "búsqueda local iterada, iterated greedy, colonia de hormigas, recocido "
        "simulado con NEH, enjambre de partículas. Tercero, algoritmos genéticos "
        "en job-shop y flow-shop híbrido, con codificaciones distintas: matriz de "
        "asignación, dos capas (secuencia y máquina), o una sola permutación de "
        "trabajos para la primera etapa. Cuarto, vecindarios grandes, porque un "
        "genético puede converger pronto a un óptimo local y hace falta un movimiento "
        "que cambie la solución de forma drástica."
    ))
    story.append(p(
        "La tabla I del original es el mapa de ese recorrido. Aquí se conserva "
        "el contenido de cada fila. La última fila es la de la propia tesis: "
        "makespan, HFFS, genético y ALNS."
    ))
    story.append(table(
        ["Ref.", "Objetivo", "Problema", "Método"],
        [
            ["[20]", "Cmax, TFT", "HFFS", "MILP"],
            ["[11]", "Cmax", "HFS", "MILP, PSO"],
            ["[21]", "Cmax y TJT", "HFS", "MILP"],
            ["[7]", "Cmax", "FFS", "MILP, PSO"],
            ["[22]", "Cmax", "FJS", "CP"],
            ["[15]", "Cmax, TFT", "FS", "ILS, IG"],
            ["[27]", "Cmax, TFT, TMIT", "FS", "ACO, LS"],
            ["[28]", "Cmax", "PFS", "SA, NEH"],
            ["[29]", "Cmax", "FS", "PSO, ILS"],
            ["[26]", "Cmax", "JS", "TS"],
            ["[18]", "Cmax y TE", "FFS", "GA, SA"],
            ["[4]", "Cmax", "HFS", "GA"],
            ["[34]", "Cmax", "HFFS", "GA"],
            ["[35]", "Cmax y TWT", "HFFS", "GA"],
            ["[17]", "Cmax", "HFS", "GA"],
            ["[8]", "Cmax", "HFS", "GA"],
            ["[24]", "Cmax", "JS", "GA"],
            ["[25]", "Cmax y cargas", "FJS", "GA, TS"],
            ["[33]", "Cmax", "FFS", "ALNS"],
            ["[40]", "Cmax", "HFS", "ALNS"],
            ["[41]", "Cmax y TWT", "DPFS", "ALNS, LS"],
            ["[42]", "TFT", "PFS", "ALNS"],
            ["[43]", "TE", "PM", "DE, ALNS"],
            ["Tesis", "Cmax", "HFFS", "GA, ALNS"],
        ],
        [1.6 * cm, 3.2 * cm, 2.2 * cm, 9.2 * cm],
    ))
    story.append(Paragraph(
        "Tabla de estudio, equivalente a la tabla I de la tesis. Las siglas de "
        "objetivo y de problema están en el pie de esa tabla: TFT es tiempo de "
        "flujo total, TJT tardanza total, TMIT ocio de máquinas, TE energía, "
        "TWT tardanza ponderada.",
        S["Caption"],
    ))
    story.append(p(
        "Dos papers de esa tabla importan para el algoritmo que luego se expone. "
        "Sioud, Gravel y Gagné (2013), la referencia [34], codifican una permutación "
        "y proponen cruces que conservan bloques. Guan y coautores (2023), la "
        "referencia [8], proponen el swap crossover y el local swap. La ALNS "
        "adaptativa que usa pesos es la de Ropke y Pisinger, citada como [47]."
    ))

    story.append(h1("3. El problema, secciones III.1 a III.3"))
    story.append(h2("Definición general"))
    story.append(p(
        "Hay un conjunto de etapas S y un conjunto de trabajos J. Cada trabajo "
        "visita un subconjunto de etapas, y cada etapa tiene un conjunto de "
        "máquinas. Al menos una etapa tiene más de una máquina: si no, no sería "
        "híbrido. Todos los trabajos comparten la secuencia de etapas. No hay "
        "ciclos: un trabajo no vuelve a una etapa."
    ))
    story.append(h2("Lo que añade la fábrica de motores"))
    story.append(bullets([
        "Pedidos. La entrada no es una lista de trabajos sueltos, sino grupos. Cada grupo es un pedido de un cliente y sus trabajos se programan en secuencia.",
        "Transporte entre máquinas. El tiempo depende de qué máquina deja el trabajo y en cuál entra. En la planta lo hacen robots. La tesis dice que ese detalle técnico no entra en los algoritmos.",
        "Buffers de entrada y de salida, de capacidad limitada, delante y detrás de cada máquina. Si la siguiente máquina no está libre, el trabajo espera ahí.",
        "Las máquinas de una misma etapa son idénticas, y también lo son las capacidades de buffer de esa etapa. El tiempo de proceso depende de la etapa y del trabajo, no de cuál máquina de la etapa lo haga.",
    ]))
    story.append(p(
        "La figura I del original dibuja tres etapas, tres trabajos de un mismo "
        "pedido, máquinas y buffers. Las líneas entre máquinas son distancia: "
        "más largas, más transporte. Unas líneas rojas entre la primera etapa y "
        "la última indican que un trabajo puede saltarse etapas."
    ))
    story.append(Paragraph(
        "Esquema de estudio, no es la figura I. Sirve para recordar los tres "
        "añadidos: pedido, viaje y buffer.",
        S["Caption"],
    ))
    story.append(h2("Cómo se escribe una solución"))
    story.append(p(
        "En un flow-shop de permutación basta una secuencia de trabajos. En un "
        "job-shop hace falta una secuencia por máquina. Aquí la tesis sigue a "
        "Sioud y coautores, con un cambio: la permutación es de pedidos, no de "
        "trabajos sueltos. Esa permutación fija el orden de entrada en la primera "
        "etapa. En cada etapa que el trabajo sí visita, la regla de menor carga "
        "(least-load) lo manda a la máquina con menor tiempo de carga, teniendo "
        "en cuenta el tiempo del trabajo."
    ))
    story.append(p(
        "Con eso ya están la asignación y la secuencia en cada máquina. Los "
        "buffers todavía no. Un modelo de programación con restricciones toma "
        "esa asignación y mueve inicios y fines para respetar las capacidades. "
        "La tesis dice que el detalle de la asignación y del modelo queda fuera "
        "de su alcance y está en Vatikiotis y coautores (2024)."
    ))

    story.append(h1("4. Por qué un genético y una ALNS"))
    story.append(p(
        "La sección IV descarta el método exacto para un caso de planta. El "
        "problema es NP-difícil, con las citas [27], [11] y [7]. Buscar el óptimo "
        "con un modelo entero no escala ni siquiera en instancias pequeñas. Una "
        "metaheurística es más rápida y no garantiza el óptimo. La tesis añade "
        "que, si está bien ajustada, puede quedar cerca."
    ))
    story.append(p(
        "Elige el genético porque la literatura de flow-shop lo usa mucho. Elige "
        "la ALNS porque en problemas muy restringidos la vecindad pequeña se "
        "queda pegada, y un vecindario grande cambia la solución de golpe. "
        "La figura II del original es el ciclo genérico: codificar, generar "
        "población, evaluar, seleccionar, cruzar, mutar, y repetir. La figura III "
        "es el ciclo de la ALNS: destruir, reconstruir, puntuar el operador y "
        "volver a elegirlo con ruleta."
    ))

    story.append(h1("5. El algoritmo genético, sección IV.1"))
    story.append(p(
        "El cromosoma es una permutación de pedidos, todos de la misma longitud. "
        "La población inicial coloca cada pedido en una posición válida al azar. "
        "La tesis lo justifica como práctica habitual, no como una construcción "
        "heurística tipo NEH. Esa semilla construida sí aparece en Sioud y "
        "coautores; aquí no se usa."
    ))
    story.append(p(
        "La aptitud, en un problema de minimizar, es el inverso del makespan: "
        "1 dividido entre Cmax. Menor makespan, mayor aptitud. La selección es "
        "ruleta. La probabilidad del cromosoma i es su aptitud dividida entre "
        "la suma de las aptitudes de la población. En cada iteración se eligen "
        "dos padres. Todos los cruces de la tesis se adaptan para producir dos hijos."
    ))
    story.append(h2("Los cuatro cruces que compara"))
    story.append(bullets([
        "LJMPX, de Sioud y coautores. Inserta un bloque aleatorio del primer padre en el hijo y completa el resto con una lista izquierda y otra derecha, eligiendo de forma voraz según una estimación del makespan.",
        "MPOBX, del mismo trabajo. Usa cuatro puntos de corte, conserva el bloque más largo de un padre y completa desde el otro, también con estimación del makespan. En el experimento final los dos se sortean al 50 % en cada generación, como proponen sus autores.",
        "PUX, cruce uniforme, tomado de Zandieh y de la línea de [35].",
        "SX, swap crossover, de Guan y coautores. El hijo se construye con una serie de intercambios para parecerse al segundo padre, y se detiene cuando el resultado es mejor que el primer padre. La tesis lo elige porque retiene más información de los padres que otros cruces publicados.",
    ]))
    story.append(p(
        "La mutación del genético final es el local swap de Guan y coautores: "
        "cambia un tramo corto del hijo mediante intercambios dentro de ese tramo. "
        "La razón de mutar, dicha en IV.1.5, es que el cruce solo recombina lo "
        "que ya está en la población. Sin mutación no entra información nueva y "
        "crece el riesgo de convergencia temprana."
    ))
    story.append(note(
        "La tesis no escribe en IV.1 el reemplazo de 28 mejores más 2 hijos, "
        "ni el tamaño 30, ni las 100 generaciones, ni la probabilidad 0,3. "
        "Eso está en el diseño experimental, sección V.2. El detalle de que "
        "se conservan exactamente 28 está en el código publicado, no en este párrafo."
    ))

    story.append(h1("6. La ALNS, sección IV.2"))
    story.append(p(
        "Parte de la búsqueda de vecindario grande de Shaw y de la versión "
        "adaptativa de Ropke y Pisinger. En cada iteración un operador destruye "
        "un trozo de la secuencia y otro lo reconstruye. Hay un conjunto de "
        "destructores y otro de reconstructores. Cada operador tiene un peso. "
        "El peso se actualiza así, con la fórmula que la tesis toma de [47] y [40]:"
    ))
    story.append(Paragraph(
        "w<sub>i,j+1</sub> = w<sub>i,j</sub> · (1 − r) + r · (p<sub>i</sub> / u<sub>i</sub>)",
        S["BodyJust"],
    ))
    story.append(p(
        "i es el operador usado en la iteración j. p es la calidad de la solución "
        "reconstruida. u es cuántas veces se ha usado ese operador. r está entre "
        "0 y 1 y reparte el peso entre el pasado y el resultado reciente. "
        "Si r es 0, el desempeño reciente no entra. En esta implementación r es "
        "0,9, tomado de [40]. Con los pesos, una ruleta elige un destructor y "
        "un reconstructor. El conteo u sirve para no usar siempre el mismo."
    ))
    story.append(h2("Destructores"))
    story.append(bullets([
        "Quitar N posiciones al azar.",
        "Quitar las N más cortas, las N más largas y las dos colas, en versión voraz. El tamaño de la destrucción lleva azar.",
        "Quitar un bloque seguido, de [42].",
        "Quitar pares de pedidos poco parecidos, con una matriz de disimilitud adaptada de [49].",
    ]))
    story.append(h2("Reconstructores"))
    story.append(bullets([
        "Volver a colocar al azar los pedidos quitados, de [42].",
        "Mejor inserción de bloque. Si se destruyó con el bloque aleatorio, este reconstructor se usa con probabilidad 1.",
        "Construcción cíclica, de [48].",
        "Intercambios voraces, definido por el autor: para cada pedido quitado prueba los swaps con los demás quitados, se queda con el de menor makespan y lo fija antes de seguir.",
    ]))
    story.append(p(
        "La aceptación de la solución reconstruida sigue el criterio de [48]. "
        "La tesis lo describe como una variación del recocido simulado que no "
        "necesita temperatura inicial ni ritmo de enfriamiento."
    ))

    story.append(h1("7. Cómo mide y cómo genera los casos"))
    story.append(p(
        "Eficiencia, en este capítulo, no es una sola cifra. Para el genético "
        "anota la aptitud máxima, la generación en que apareció, el tiempo hasta "
        "ese momento y el tiempo total. Para la ALNS anota el makespan mínimo, "
        "la iteración en que apareció, el tiempo hasta ese momento y el tiempo "
        "total. Además, los dos usan la diferencia porcentual relativa:"
    ))
    story.append(Paragraph(
        "RPD = (solución − mejor) / mejor",
        S["BodyJust"],
    ))
    story.append(p(
        "En el cuerpo de la sección V, «mejor» es el menor makespan que ese "
        "mismo algoritmo obtuvo en ejecuciones del mismo tipo de problema "
        "(mismos pedidos y mismas etapas). No es el mejor entre genético y ALNS, "
        "porque primero analiza cada método por separado. El pie de la tabla II, "
        "en cambio, dice que ahí el mejor es el de la misma instancia entre todos "
        "los operadores de cruce. Son dos lecturas, y las dos están escritas."
    ))
    story.append(h2("Las 27 instancias"))
    story.append(p(
        "No hay una tabla medida en la fábrica. El generador mezcla rangos de "
        "Naderi y coautores con reglas propias para pedidos, buffers y transporte."
    ))
    story.append(table(
        ["Pieza", "Cómo se sortea"],
        [
            ["Etapas", "3, 6 o 9"],
            ["Máquinas por etapa", "entero uniforme de 1 a 3"],
            ["Pedidos", "10, 30 o 50"],
            ["Trabajos por pedido", "entero uniforme de 1 a 3"],
            ["Buffer", "entero uniforme de 1 a 2"],
            ["Tiempo de proceso", "entero uniforme de 2 a 15"],
            ["Saltarse una etapa", "probabilidad 0,2"],
            ["Transporte", "r entre 1 y 4, multiplicado por (s − s′)"],
            ["Versiones", "3 por cada par etapas × pedidos"],
        ],
        [5.2 * cm, 11 * cm],
    ))
    story.append(Paragraph(
        "Reglas de la sección V.1. El total es 3 × 3 × 3 = 27 instancias.",
        S["Caption"],
    ))
    story.append(note(
        "La fórmula de transporte está impresa como r · (s − s′). El párrafo "
        "dice que las etapas más lejanas tienen mayor tiempo de viaje. Al estudiar, "
        "conviene tener las dos cosas a la vista: la fórmula tal como está escrita "
        "y la intención que el párrafo declara."
    ))
    story.append(h2("El diseño del experimento"))
    story.append(p(
        "Tras una prueba preliminar sobre una muestra al azar, fija población 30, "
        "100 generaciones y probabilidad de mutación 0,3. Para que la comparación "
        "sea pareja, la ALNS dispone del mismo tiempo que tardó el genético "
        "correspondiente, y arranca en la mejor solución de la población inicial "
        "del genético, no en la solución final."
    ))
    story.append(p(
        "Primero compara cruces en una muestra de instancias y se queda con uno "
        "para el resto. Cada método se ejecuta tres veces por instancia y se "
        "publica el promedio. Son 3 × 27 = 81 ejecuciones por metaheurística. "
        "La máquina es un Intel Core i5-6200U a 2,30 GHz, con 8 GB de RAM, "
        "Windows 10 y Python 3.10.11."
    ))

    story.append(h1("8. Resultados de los cruces"))
    story.append(p(
        "La tabla II compara tres esquemas en tres tamaños de muestra. Cada celda "
        "es el promedio de tres ejecuciones. Los tiempos están en segundos."
    ))
    story.append(table(
        ["Operador", "Métrica", "10×9", "30×6", "50×3"],
        [
            ["LJMPX-MPOBX", "Aptitud", "0,005736", "0,004666", "0,003509"],
            ["", "RPD", "0,001916", "0,001558", "0,003521"],
            ["", "Generación", "42,67", "86,33", "53,67"],
            ["", "Tiempo al mejor", "481,4", "7241,9", "7399,0"],
            ["", "Tiempo total", "1086,4", "8779,5", "14413,6"],
            ["PUX", "Aptitud", "0,005609", "0,004546", "0,003492"],
            ["", "RPD", "0,024904", "0,028037", "0,008216"],
            ["", "Generación", "58,67", "82,33", "72,00"],
            ["", "Tiempo al mejor", "113,6", "118,4", "101,0"],
            ["", "Tiempo total", "175,4", "146,8", "138,6"],
            ["SX", "Aptitud", "0,005672", "0,004567", "0,003501"],
            ["", "RPD", "0,013410", "0,023364", "0,005869"],
            ["", "Generación", "41,67", "90,00", "61,33"],
            ["", "Tiempo al mejor", "174,9", "395,3", "409,9"],
            ["", "Tiempo total", "322,8", "421,0", "700,0"],
        ],
        [3.1 * cm, 3.1 * cm, 3.3 * cm, 3.3 * cm, 3.4 * cm],
    ))
    story.append(Paragraph(
        "Tabla de estudio a partir de la tabla II. Generaciones y tiempos largos "
        "van redondeados al segundo decimal o a un decimal; la aptitud y el RPD "
        "conservan los dígitos publicados.",
        S["Caption"],
    ))
    story.append(p(
        "LJMPX-MPOBX tiene el mejor RPD y la mejor aptitud de los tres, y "
        "encuentra su mejor solución en unas 60 generaciones de media. Como el "
        "tope es 100, la tesis lee esas 60 como un rasgo favorable, no como "
        "convergencia temprana. El costo es el tiempo: dice que puede exigir "
        "hasta 35 veces más, en promedio, que los otros dos. PUX es el más rápido "
        "y el peor en aptitud y en RPD, y su tiempo casi no cambia con el tamaño. "
        "SX queda en el medio en calidad, en generaciones y en tiempo."
    ))
    story.append(p(
        "La recomendación del capítulo es usar LJMPX-MPOBX cuando la calidad "
        "es lo crítico, PUX cuando hacen falta muchos horarios en poco tiempo, "
        "y SX cuando se busca un punto medio. Para el resto de los experimentos "
        "elige SX, porque quiere un método usable en una planta real y no quiere "
        "los tiempos de LJMPX-MPOBX."
    ))

    story.append(h1("9. El genético con SX, en las 27 instancias"))
    story.append(p(
        "La tabla III es un promedio por tamaño. Cada fila junta las tres versiones "
        "de ese par pedidos × etapas, y cada versión se corrió tres veces."
    ))
    story.append(table(
        ["Pedidos×etapas", "Aptitud", "Makespan", "t mejor", "t total", "Gen.", "RPD"],
        [
            ["10×3", "0,011922", "83,878", "60,9", "103,5", "48,8", "0,299"],
            ["30×3", "0,002103", "475,511", "51,5", "511,4", "10,1", "0,084"],
            ["50×3", "0,003488", "286,697", "635,1", "815,4", "72,0", "0,002"],
            ["10×6", "0,008242", "121,329", "63,5", "145,5", "39,4", "0,408"],
            ["30×6", "0,003636", "275,027", "441,1", "564,1", "73,6", "0,338"],
            ["50×6", "0,001836", "544,662", "926,2", "1469,7", "60,6", "0,572"],
            ["10×9", "0,005496", "181,950", "73,4", "156,7", "44,6", "0,047"],
            ["30×9", "0,002621", "381,533", "778,0", "892,4", "81,9", "0,439"],
            ["50×9", "0,002038", "490,677", "2268,2", "2518,9", "91,6", "0,391"],
        ],
        [2.6 * cm, 2.1 * cm, 2.2 * cm, 1.8 * cm, 2.0 * cm, 1.6 * cm, 1.9 * cm],
    ))
    story.append(Paragraph(
        "Tabla de estudio a partir de la tabla III. Aptitud y makespan conservan "
        "tres decimales publicados en el makespan. Tiempos y generación están "
        "redondeados para leer; el original trae más decimales.",
        S["Caption"],
    ))
    story.append(table(
        ["Grupo", "Aptitud", "Makespan", "t mejor", "t total", "Gen.", "RPD"],
        [
            ["10 pedidos", "0,008553", "116,91", "65,9", "135,3", "44,3", "0,251"],
            ["30 pedidos", "0,002787", "358,80", "423,6", "656,0", "55,2", "0,287"],
            ["50 pedidos", "0,002454", "407,50", "1276,5", "1601,4", "74,7", "0,322"],
            ["3 etapas", "0,005838", "171,29", "249,2", "476,8", "43,6", "0,128"],
            ["6 etapas", "0,004571", "218,77", "476,9", "726,4", "57,9", "0,439"],
            ["9 etapas", "0,003385", "295,42", "1039,9", "1189,3", "72,7", "0,292"],
        ],
        [2.6 * cm, 2.1 * cm, 2.2 * cm, 1.8 * cm, 2.0 * cm, 1.6 * cm, 1.9 * cm],
    ))
    story.append(Paragraph(
        "Tabla de estudio a partir de la tabla IV, promedios por número de pedidos "
        "y por número de etapas.",
        S["Caption"],
    ))
    story.append(p(
        "La lectura de la tesis: al crecer el problema crecen las generaciones, "
        "el tiempo y el RPD. El makespan tarda más en aparecer. Lee eso como "
        "señal de que el SX se defiende mejor en secuencias cortas, y de que el "
        "riesgo de convergencia temprana no aumenta con el tamaño, porque el "
        "mejor sigue apareciendo tarde. El RPD más alto del genético, en el "
        "corte por etapas, está en seis etapas."
    ))
    story.append(note(
        "El makespan de la tabla IV no es el promedio de los makespan de la "
        "tabla III. Es el inverso de la aptitud promedio. Por ejemplo, "
        "1 / 0,008553 da 116,9, que es la celda de 10 pedidos. El promedio "
        "aritmético de 83,878, 121,329 y 181,950 es 129,1, y ese número no "
        "está en la tabla. Los tiempos y las generaciones sí son promedios "
        "aritméticos de las tres filas."
    ))

    story.append(h1("10. La ALNS y la comparación"))
    story.append(table(
        ["Pedidos×etapas", "Makespan", "Iter. mejor", "Iter. total", "t mejor", "t total", "RPD"],
        [
            ["10×3", "87,89", "85,3", "314,4", "27,7", "104,0", "0,331"],
            ["30×3", "477,00", "7,1", "238,3", "17,3", "515,2", "0,084"],
            ["50×3", "287,56", "32,1", "106,2", "245,4", "838,4", "0,005"],
            ["10×6", "134,11", "78,0", "360,1", "32,5", "146,1", "0,396"],
            ["30×6", "293,22", "92,2", "147,8", "331,7", "576,5", "0,357"],
            ["50×6", "604,11", "60,2", "101,1", "872,1", "1540,1", "0,585"],
            ["10×9", "181,56", "44,4", "314,4", "20,9", "157,3", "0,025"],
            ["30×9", "408,22", "46,1", "154,4", "311,0", "897,8", "0,422"],
            ["50×9", "528,67", "54,2", "94,4", "1661,0", "2579,8", "0,380"],
        ],
        [2.5 * cm, 2.1 * cm, 2.1 * cm, 2.1 * cm, 1.8 * cm, 2.0 * cm, 1.6 * cm],
    ))
    story.append(Paragraph(
        "Tabla de estudio a partir de la tabla V.",
        S["Caption"],
    ))
    story.append(table(
        ["Grupo", "Makespan", "Iter. mejor", "Iter. total", "t mejor", "t total", "RPD"],
        [
            ["10 pedidos", "134,52", "69,3", "329,7", "27,0", "135,8", "0,250"],
            ["30 pedidos", "392,81", "48,8", "180,2", "220,0", "663,2", "0,287"],
            ["50 pedidos", "473,44", "48,2", "100,6", "926,2", "1652,7", "0,323"],
            ["3 etapas", "284,15", "41,5", "219,7", "96,8", "485,8", "0,140"],
            ["6 etapas", "343,81", "76,8", "203,0", "412,1", "754,2", "0,437"],
            ["9 etapas", "372,81", "48,3", "187,8", "664,3", "1211,7", "0,275"],
        ],
        [2.5 * cm, 2.1 * cm, 2.1 * cm, 2.1 * cm, 1.8 * cm, 2.0 * cm, 1.6 * cm],
    ))
    story.append(Paragraph(
        "Tabla de estudio a partir de la tabla VI.",
        S["Caption"],
    ))
    story.append(p(
        "La comparación de makespan, fila a fila, entre la tabla III y la tabla V:"
    ))
    story.append(table(
        ["Tamaño", "Genético", "ALNS", "Menor makespan"],
        [
            ["10×3", "83,878", "87,89", "Genético"],
            ["30×3", "475,511", "477,00", "Genético"],
            ["50×3", "286,697", "287,56", "Genético"],
            ["10×6", "121,329", "134,11", "Genético"],
            ["30×6", "275,027", "293,22", "Genético"],
            ["50×6", "544,662", "604,11", "Genético"],
            ["10×9", "181,950", "181,56", "ALNS"],
            ["30×9", "381,533", "408,22", "Genético"],
            ["50×9", "490,677", "528,67", "Genético"],
        ],
        [3.2 * cm, 3.5 * cm, 3.5 * cm, 6 * cm],
    ))
    story.append(Paragraph(
        "Comparación armada para estudiar. No es una tabla de la tesis. "
        "Ocho filas favorecen al genético. La excepción es 10 pedidos y 9 etapas.",
        S["Caption"],
    ))
    story.append(p(
        "La tesis lee la diferencia de iteraciones de la ALNS así: encuentra "
        "su mejor solución mucho antes de agotar las iteraciones. Como el "
        "genético obtiene mejor makespan, concluye que la ALNS se estanca en "
        "un óptimo local, no que ya hubiera llegado a un resultado tan bueno "
        "que no cupiera mejorar. A la vez, llega antes. En 10×3 el tiempo hasta "
        "el mejor es 27,7 s frente a 60,9 s del genético. Por eso la recomienda "
        "cuando hacen falta horarios rápidos y la calidad no es lo crítico, y "
        "sugiere acortarle el límite de tiempo. Advierte que el resultado depende "
        "de los operadores elegidos."
    ))
    story.append(p(
        "El caso que más separa los dos makespan, entre las nueve filas, es "
        "50 pedidos y 6 etapas: 544,662 frente a 604,11. El RPD más alto, en "
        "los dos métodos, aparece con seis etapas."
    ))

    story.append(h1("11. Ajustar parámetros"))
    story.append(p(
        "Hasta aquí todos los genéticos usan 30, 100 y 0,3. La sección V.6 pregunta "
        "si un juego de parámetros distinto, elegido por tamaño de problema, mejora. "
        "No prueba todas las combinaciones. Usa el estimador de Parzen en árbol "
        "de la biblioteca Optuna, tres iteraciones, y se queda con el mejor juego "
        "de esas tres. Los rangos son: población de 30 a 100, generaciones de 100 "
        "a 150, y probabilidad de mutación en el conjunto 0,5, 0,6, …, 1."
    ))
    story.append(note(
        "El 0,3 de la comparación principal no está dentro del rango de mutación "
        "que Optuna recorre. El ajuste busca probabilidades de 0,5 en adelante."
    ))
    story.append(table(
        ["Pedidos×etapas", "Aptitud", "Makespan", "RPD"],
        [
            ["10×3", "0,011997", "83,354", "0,313"],
            ["30×3", "0,002103", "475,511", "0,084"],
            ["50×3", "0,003505", "285,306", "0,001"],
            ["10×6", "0,008303", "120,438", "0,371"],
            ["30×6", "0,003669", "272,553", "0,335"],
            ["50×6", "0,001845", "542,005", "0,571"],
            ["10×9", "0,005551", "180,147", "0,036"],
            ["30×9", "0,002638", "379,075", "0,390"],
            ["50×9", "0,002042", "489,715", "0,376"],
        ],
        [3.5 * cm, 3.5 * cm, 4 * cm, 5.2 * cm],
    ))
    story.append(Paragraph(
        "Tabla de estudio a partir de la tabla VII, parámetros ajustados por tamaño.",
        S["Caption"],
    ))
    story.append(table(
        ["Grupo", "Aptitud", "Makespan", "RPD"],
        [
            ["10 pedidos", "0,008617", "116,049", "0,240"],
            ["30 pedidos", "0,002803", "356,760", "0,270"],
            ["50 pedidos", "0,002464", "405,844", "0,316"],
            ["3 etapas", "0,005868", "170,415", "0,133"],
            ["6 etapas", "0,004606", "217,108", "0,426"],
            ["9 etapas", "0,003411", "293,169", "0,268"],
        ],
        [3.5 * cm, 3.5 * cm, 4 * cm, 5.2 * cm],
    ))
    story.append(Paragraph(
        "Tabla de estudio a partir de la tabla VIII.",
        S["Caption"],
    ))
    story.append(p(
        "Frente a las tablas III y IV, la tesis ve una mejora pequeña y consistente "
        "en aptitud y en RPD. No es grande en ninguna fila. Como solo hubo tres "
        "ensayos de Optuna, deja abierta la posibilidad de mejorar más con más ensayos. "
        "En 30×3 el makespan publicado no se mueve: 475,511 en las dos tablas."
    ))

    story.append(h1("12. Conclusión y lo que deja pendiente"))
    story.append(p(
        "La sección VI concluye que el genético es más adecuado que la ALNS cuando "
        "el makespan debe ser lo más bajo posible. En ese caso el horario se calcula "
        "con antelación, de un día para otro, porque el tiempo de cómputo es alto. "
        "La ALNS conviene cuando hay que producir muchos horarios, o cuando la planta "
        "cambia y el horario se necesita enseguida. También deja como resultado la "
        "comparación de cruces y el valor de ajustar parámetros por tipo de planta, "
        "en lugar de un solo juego para todos los tamaños."
    ))
    story.append(p(
        "La sección VII propone tres continuaciones: medir throughput y utilización "
        "de máquinas, probar otros destructores y reconstructores en las mismas "
        "instancias, y configurar con más cuidado el estimador de Parzen."
    ))

    story.append(h1("13. Qué de esta tesis entra en cada práctica, y qué no"))
    story.append(p(
        "Las cifras de las tablas III y V son de la tesis. No son las de la planta "
        "de 8 pedidos de la calificada 3, ni las 30 corridas de la calificada 5."
    ))
    story.append(bullets([
        "De la tesis se cita la fila 50×6: makespan 544,662 del genético y 604,11 de la ALNS, con el mismo tiempo de cómputo.",
        "De la tesis se cita que el genético queda mejor en 8 de los 9 tamaños. La excepción publicada es 10×9: 181,950 frente a 181,56.",
        "De la tesis se citan los parámetros 30, 100 y 0,3, y que la ALNS arranca en el mejor individuo de la población inicial.",
        "El 83 de la semilla 2025 es una réplica posterior, en otra planta. No es el 83,878 de la fila 10×3.",
        "El óptimo 66 y el 57 % de 30 corridas son un experimento del reporte de la calificada 5, con la aptitud sin el ajuste de buffers. La tesis no publica ese óptimo.",
    ]))

    story.append(h1("14. Registro de las diez revisiones"))
    story.append(p(
        "Cada pasada contrastó esta guía con el PDF de la tesis. Lo que estaba "
        "mal se corrigió en el texto de arriba. Aquí queda la lista."
    ))
    revisiones = [
        ["1", "El índice de la tesis anuncia una sección VII y el cierre parecía terminar en VI.", "Se añadió el trabajo futuro: throughput, otros operadores de la ALNS y más ensayos de Optuna."],
        ["2", "Era fácil decir que la ALNS arranca en el mejor horario final del genético.", "El texto de V.2 dice la mejor solución de la población inicial. La guía dice eso."],
        ["3", "El RPD se leía como distancia al mejor entre los dos algoritmos.", "En la sección V el denominador es el mejor del mismo algoritmo y del mismo tipo de instancia. El pie de la tabla II usa, en cambio, el mejor entre operadores. Las dos lecturas quedaron escritas."],
        ["4", "La tabla IV parecía el promedio de los makespan de la tabla III.", "La aptitud, el tiempo y la generación sí promedian las tres filas. El makespan de la tabla IV es el inverso de la aptitud media. 1/0,008553 da 116,9, no 129."],
        ["5", "La tabla VI se revisó con la misma sospecha.", "Ahí el makespan sí es el promedio aritmético. (87,89 + 134,11 + 181,56) / 3 = 134,52. No se unificó el criterio: cada tabla se dejó como está publicada."],
        ["6", "«Hasta 35 veces más lento» se iba a copiar como si fuera una celda.", "Se dejó como frase del autor. En la tabla, 14413,6 / 700,0 es unas 21 veces frente al SX en 50×3, y 8779,5 / 146,8 es unas 60 veces frente al PUX en 30×6."],
        ["7", "La cuenta de 8 de 9 se rehízo fila a fila.", "Solo 10×9 favorece a la ALNS, por 181,56 contra 181,950. Las otras ocho favorecen al genético. La fila más separada es 50×6."],
        ["8", "El ajuste con Optuna se contaba como una búsqueda alrededor de Pm = 0,3.", "El rango publicado es 0,5, 0,6, …, 1. El 0,3 de la comparación principal no entra en ese barrido. Son tres iteraciones, no una búsqueda exhaustiva."],
        ["9", "Población, generaciones y probabilidad se habían colocado dentro de IV.1.", "En el capítulo del algoritmo no están. Están en V.2, después de la prueba preliminar. El reemplazo de 28 + 2 no está en la tesis; está en el código."],
        ["10", "La fórmula de transporte se iba a escribir como distancia absoluta.", "Se dejó r · (s − s′), que es lo impreso, y al lado la frase del párrafo: las etapas lejanas tienen mayor tiempo de viaje."],
    ]
    story.append(table(
        ["Pasada", "Qué no cuadraba", "Cómo quedó"],
        revisiones,
        [1.5 * cm, 7.2 * cm, 7.5 * cm],
    ))
    story.append(Spacer(1, 8))
    story.append(p(
        "Fuente de las cifras: Ilias Mpourdakos, A Comparison Between Metaheuristics "
        "in Production Scheduling Optimization, Athens University of Economics and "
        "Business, 2025, tablas II a VIII y secciones III a VII. Esta guía es material "
        "de estudio del curso. No se distribuye como edición de la tesis."
    ))

    doc = SimpleDocTemplate(
        str(OUT),
        pagesize=A4,
        leftMargin=1.8 * cm,
        rightMargin=1.8 * cm,
        topMargin=1.6 * cm,
        bottomMargin=1.7 * cm,
        title="Guía de estudio — Mpourdakos 2025",
        author="Guía de estudio del curso",
    )
    doc.build(story, onFirstPage=footer, onLaterPages=footer)
    print(OUT)


if __name__ == "__main__":
    build()
