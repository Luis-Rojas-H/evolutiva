"""
Réplica didáctica del algoritmo genético de Mpourdakos (2025).

Qué se respeta de la tesis (secciones IV.1 y V.2) y del repositorio
https://github.com/HliasMpGH/hffs-optimization-thesis :

- cromosoma = permutación de órdenes
- población aleatoria, ruleta, dos padres, cruce SX, mutación local swap
- población 30, 100 generaciones, probabilidad de mutación 0,3
- elitismo: se conservan las 28 mejores listas y entran los dos hijos
- fitness = 1 / Cmax
- decodificación least-load y ajuste de buffers

Qué se cambia, y por qué:

- El repositorio resuelve los buffers con IBM CP Optimizer (docplex/cplex),
  de pago y con límite en la edición gratuita. Aquí el mismo modelo de
  intervalos se resuelve con OR-Tools CP-SAT, gratuito.
- La mutación del archivo src/opt/operator/mutation.py intercambia otra vez
  con el vecino izquierdo en la rama que debía mirar a la derecha (usa k-i
  en las dos ramas). Esta réplica hace el intercambio local como lo describe
  la tesis: prueba vecinos a la izquierda y a la derecha.
- La planta de la exposición es una muestra pequeña (3 etapas, 8 órdenes).
  La tesis experimenta con 10, 30 y 50 órdenes. Los parámetros del genético
  sí son los de la comparación publicada.
- La ALNS del repositorio (src/opt/alns.py) también se corre en esta planta.
  Parte del mejor cromosoma inicial del genético, como alns_experiments.py.
  El costo es el makespan de least-load, no CPLEX. La parada repetible es un
  número fijo de iteraciones: en 8 órdenes el reloj de la tesis no alcanza
  a distinguir los dos métodos.
"""

from __future__ import annotations

import math
import random
import time
from dataclasses import dataclass, field

import numpy as np
from ortools.sat.python import cp_model

# Parámetros de la comparación principal de la tesis (sección V.2).
POP_SIZE = 30
P_MUT = 0.3
G_MAX = 100
N_STAGES = 3
N_ORDERS = 8
# Semilla de la demostración, la misma del cuaderno de parámetros.
# La tesis fija la población, las generaciones y la probabilidad de mutación.
# No publica este número.
SEED = 2025
# Iteraciones de la ALNS en la muestra. El repositorio para por reloj, con el
# tiempo que tardó el genético. Aquí el presupuesto queda fijo para que la
# misma semilla repita el mismo makespan. r = 0,9 es el del repositorio
# (Shao et al., 2024, tal como lo cita alns.py).
ALNS_ITER = 400
ALNS_R = 0.9
# Fila de las tablas III y V donde el genético se separa con claridad.
# No sale de esta semilla: es el promedio publicado, con el mismo tiempo de cómputo.
TESIS_DONDE_GANA_EL_GENETICO = {
    "ordenes": 50,
    "etapas": 6,
    "genetico": 544.66,
    "alns": 604.11,
    "mejor": "genetico",
}
# Búsqueda sin OR-Tools, tres tomas en esta máquina. La semilla 2025 empata en 83.
TIEMPO_BUSQUEDA_REFERENCIA = {"genetico": 0.11, "alns": 0.26}


@dataclass
class Instancia:
    n_stages: int
    n_orders: int
    orders: dict  # "Order-i" -> [job, ...]
    stages: dict  # "Stage_s" -> [máquina, ...]
    process: dict  # stage -> job -> tiempo (0 = se salta)
    trans: dict  # máquina origen -> máquina destino -> tiempo
    wip: dict  # máquina -> {"in", "out"}
    job_stage: dict  # job -> [etapas]
    n_jobs: int
    maquinas_por_etapa: list
    resumen: dict = field(default_factory=dict)


def generar_instancia(seed: int, n_stages: int = N_STAGES, n_orders: int = N_ORDERS) -> Instancia:
    """Genera una planta con las reglas descritas en la sección V.1 de la tesis.

    Máquinas por etapa: U{1,3}, y al menos una etapa tiene más de una máquina
    (si no, no sería un flow-shop híbrido). La etapa 1 siempre se procesa.
    En las demás, el trabajo se salta con probabilidad 0,2. Tiempos de proceso
    U{2,15}. Transporte U{1,4} por la distancia entre etapas. Buffers U{1,2};
    la entrada de la primera etapa y la salida de la última quedan sin límite,
    igual que en instance_generator.py del repositorio.
    """
    rng = random.Random(seed)
    order_jobs = {}
    cursor = 0
    for o in range(n_orders):
        n = rng.randint(1, 3)
        order_jobs[o] = list(range(cursor, cursor + n))
        cursor += n

    proc_num = {}
    for jobs in order_jobs.values():
        for j in jobs:
            proc_num[j] = {}
            for s in range(n_stages):
                if s == 0 or rng.random() < 0.8:
                    proc_num[j][s] = rng.randint(2, 15)
                else:
                    proc_num[j][s] = 0

    while True:
        nm = [rng.randint(1, 3) for _ in range(n_stages)]
        if max(nm) > 1:
            break

    def machine(s, m):
        return f"Stage_{s}-Machine_{m}"

    trans = {}
    for s1 in range(n_stages - 1):
        for m1 in range(nm[s1]):
            src = machine(s1, m1)
            trans[src] = {}
            for s2 in range(s1 + 1, n_stages):
                for m2 in range(nm[s2]):
                    trans[src][machine(s2, m2)] = rng.randint(1, 4) * (s2 - s1)

    stages = {}
    wip = {}
    for s in range(n_stages):
        names = [machine(s, m) for m in range(nm[s])]
        stages[f"Stage_{s}"] = names
        wi, wo = rng.randint(1, 2), rng.randint(1, 2)
        if s == 0:
            wi = 10**6
        if s == n_stages - 1:
            wo = 10**6
        for name in names:
            wip[name] = {"in": wi, "out": wo}

    orders = {f"Order-{o}": [f"Order_{o}-Job_{j}" for j in js] for o, js in order_jobs.items()}
    process = {
        f"Stage_{s}": {f"Order_{o}-Job_{j}": proc_num[j][s] for o, js in order_jobs.items() for j in js}
        for s in range(n_stages)
    }
    job_stage = {}
    for o, js in order_jobs.items():
        for j in js:
            name = f"Order_{o}-Job_{j}"
            job_stage[name] = [f"Stage_{s}" for s in range(n_stages) if proc_num[j][s] > 0]

    return Instancia(
        n_stages=n_stages,
        n_orders=n_orders,
        orders=orders,
        stages=stages,
        process=process,
        trans=trans,
        wip=wip,
        job_stage=job_stage,
        n_jobs=cursor,
        maquinas_por_etapa=nm,
        resumen={
            "semilla": seed,
            "etapas": n_stages,
            "ordenes": n_orders,
            "trabajos": cursor,
            "maquinas_por_etapa": nm,
            "maquinas": int(sum(nm)),
        },
    )


def least_load(inst: Instancia, seq: list[int]):
    """Asigna cada trabajo, en cada etapa, a la máquina donde puede empezar antes."""
    loads = {m: 0 for names in inst.stages.values() for m in names}
    job_order = {m: [] for names in inst.stages.values() for m in names}
    job_cell = {j: [] for jobs in inst.orders.values() for j in jobs}
    completion = {}

    for o in seq:
        for job in inst.orders[f"Order-{int(o)}"]:
            previous = None
            for stage in inst.job_stage[job]:
                best_m, best_start = None, math.inf
                p = inst.process[stage][job]
                for cell in inst.stages[stage]:
                    ready = 0 if previous is None else completion[job][previous[0]] + inst.trans[previous[1]][cell]
                    start = max(ready, loads[cell])
                    if start < best_start:
                        best_m, best_start = cell, start
                end = best_start + p
                completion.setdefault(job, {})[stage] = end
                loads[best_m] = end
                job_order[best_m].append(job)
                job_cell[job].append(best_m)
                previous = (stage, best_m)
    return max(loads.values()), job_order, job_cell


def ajustar_buffers(inst: Instancia, job_order, job_cell, cmax_hint: int, time_limit: float = 2.0):
    """Modelo de intervalos equivalente al del repositorio, resuelto con OR-Tools.

    Devuelve el makespan y, si se pide un horario, las ventanas de proceso.
    Si el solver no llega a una solución factible a tiempo, se usa el makespan
    de least-load: en la muestra pequeña eso solo ocurre si el límite es corto.
    """
    md = cp_model.CpModel()
    horizon = max(int(cmax_hint) * 3, 50)
    task, wb, wa = {}, {}, {}
    jobs = [j for js in inst.orders.values() for j in js]

    for job in jobs:
        for idx, stage in enumerate(inst.job_stage[job]):
            m = job_cell[job][idx]
            k = (job, stage, m)
            p = int(inst.process[stage][job])
            s0, e0, d0 = md.NewIntVar(0, horizon, ""), md.NewIntVar(0, horizon, ""), md.NewIntVar(0, horizon, "")
            wb[k] = (s0, e0, md.NewIntervalVar(s0, d0, e0, ""))
            s1, e1, d1 = md.NewIntVar(0, horizon, ""), md.NewIntVar(0, horizon, ""), md.NewIntVar(p, horizon, "")
            task[k] = (s1, e1, md.NewIntervalVar(s1, d1, e1, ""), p)
            s2, e2, d2 = md.NewIntVar(0, horizon, ""), md.NewIntVar(0, horizon, ""), md.NewIntVar(0, horizon, "")
            wa[k] = (s2, e2, md.NewIntervalVar(s2, d2, e2, ""))
            md.Add(s1 == e0)
            md.Add(s2 == e1)

    cmax = md.NewIntVar(0, horizon, "cmax")
    for k in task:
        md.Add(cmax >= task[k][1])

    for job in jobs:
        el = inst.job_stage[job]
        for idx in range(len(el) - 1):
            m_prev, m_next = job_cell[job][idx], job_cell[job][idx + 1]
            viaje = int(math.ceil(inst.trans[m_prev][m_next]))
            md.Add(wb[(job, el[idx + 1], m_next)][0] == wa[(job, el[idx], m_prev)][1] + viaje)

    for stage, machines in inst.stages.items():
        for m in machines:
            seq = [j for j in job_order[m] if stage in inst.job_stage[j] and job_cell[j][inst.job_stage[j].index(stage)] == m]
            if not seq:
                continue
            if inst.wip[m]["in"] < 10**5:
                md.AddCumulative([wb[(j, stage, m)][2] for j in seq], [1] * len(seq), int(inst.wip[m]["in"]))
            if inst.wip[m]["out"] < 10**5:
                md.AddCumulative([wa[(j, stage, m)][2] for j in seq], [1] * len(seq), int(inst.wip[m]["out"]))
            md.AddNoOverlap([task[(j, stage, m)][2] for j in seq])
            for a, b in zip(seq[:-1], seq[1:]):
                md.Add(task[(a, stage, m)][1] <= task[(b, stage, m)][0])

    md.Minimize(cmax)
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = time_limit
    solver.parameters.num_workers = 1
    status = solver.Solve(md)
    if status not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return int(cmax_hint), None, "LEAST_LOAD"
    horario = {}
    for oname, js in inst.orders.items():
        horario[oname] = {}
        for job in js:
            horario[oname][job] = {}
            for stage in inst.job_stage[job]:
                m = job_cell[job][inst.job_stage[job].index(stage)]
                k = (job, stage, m)
                horario[oname][job][m] = {
                    "start": solver.Value(task[k][0]),
                    "end": solver.Value(task[k][1]),
                    "p": task[k][3],
                }
    etiqueta = "OPTIMAL" if status == cp_model.OPTIMAL else "FEASIBLE"
    return int(solver.Value(cmax)), horario, etiqueta


class Evaluador:
    """Durante la búsqueda usa least-load, que es la asignación de la tesis.

    El modelo de buffers se reserva para certificar los horarios que se
    exponen (mejor y peor inicial, hijos de la primera generación y mejor
    final). En la muestra pequeña esos dos números coinciden cuando el
    espacio de espera no llega a frenar a nadie. Así la corrida cabe en
    Colab sin el solver de pago.
    """

    def __init__(self, inst: Instancia, time_limit: float = 2.0):
        self.inst = inst
        self.time_limit = time_limit
        self.cache: dict[tuple, dict] = {}

    def __call__(self, seq, con_horario: bool = False) -> dict:
        key = tuple(int(x) for x in seq)
        hit = self.cache.get(key)
        if hit is None:
            cmax_ll, job_order, job_cell = least_load(self.inst, list(key))
            hit = {
                "seq": list(key),
                "cmax": int(cmax_ll),
                "cmax_sin_buffers": int(cmax_ll),
                "fitness": 1.0 / int(cmax_ll),
                "horario": None,
                "job_order": job_order,
                "job_cell": job_cell,
                "estado": "LEAST_LOAD",
            }
            self.cache[key] = hit
        if con_horario and hit["estado"] == "LEAST_LOAD":
            cmax, horario, estado = ajustar_buffers(
                self.inst, hit["job_order"], hit["job_cell"], hit["cmax_sin_buffers"], self.time_limit
            )
            hit["cmax_cp"] = int(cmax)
            hit["horario"] = horario
            hit["estado"] = estado
        return hit


def ruleta(fits: np.ndarray, rng: np.random.Generator, k: int = 2):
    probs = fits / fits.sum()
    cum = np.cumsum(probs)
    giros = rng.random(k)
    elegidos = [int(np.searchsorted(cum, r, side="right")) for r in giros]
    return elegidos, giros.tolist(), probs


def cruce_sx(p1, p2, fitness) -> tuple[np.ndarray, list]:
    """Cruce SX del repositorio: el hijo nace como el primer padre y se acerca
    al segundo por intercambios. Se detiene en la primera mejora."""
    hijo = np.array(p1, dtype=int).copy()
    ref = fitness(hijo)
    traza = [{"paso": 0, "swap": None, "hijo": hijo.tolist(), "cmax": None, "mejora": False}]
    for i in range(len(hijo)):
        if hijo[i] == p2[i]:
            continue
        j = int(np.where(hijo == p2[i])[0][0])
        hijo[i], hijo[j] = hijo[j], hijo[i]
        nuevo = fitness(hijo)
        mejora = nuevo > ref
        traza.append(
            {"paso": len(traza), "swap": (i, j), "hijo": hijo.tolist(), "cmax": None, "mejora": mejora}
        )
        if mejora:
            return hijo, traza
    return hijo, traza


def mutacion_local_swap(hijos: np.ndarray, rng: np.random.Generator, fitness, p_mut: float = P_MUT):
    """Intercambio local corregido.

    La tesis (IV.1.5) pide cambiar un tramo corto del hijo. El repositorio,
    en las dos ramas del bucle, intercambia k con k-i. Aquí la segunda rama
    intercambia k con k+i, es decir el vecino de la derecha, a distancia 1, 2 y 3.
    Solo se acepta el intercambio si el fitness sube. Se muta como mucho un hijo.
    """

    def swap(orden, i, j):
        t = orden.copy()
        t[i], t[j] = t[j], t[i]
        return t

    def mutar(orden):
        actual = orden.copy()
        k = int(rng.integers(0, len(orden)))
        intentos = []
        for dist in range(1, 4):
            for lado, destino in (("izquierda", k - dist), ("derecha", k + dist)):
                if 0 <= destino < len(orden):
                    candidato = swap(actual, k, destino)
                    antes = fitness(actual)
                    acepta = fitness(candidato) > antes
                    intentos.append(
                        {
                            "gen": k,
                            "lado": lado,
                            "con": int(destino),
                            "cmax": int(round(1 / fitness(candidato))),
                            "acepta": bool(acepta),
                        }
                    )
                    if acepta:
                        actual = candidato
        return actual, k, intentos

    u = float(rng.random())
    info = {"u": u, "aplicada": False, "hijo": None, "gen": None, "intentos": []}
    if u > p_mut:
        return hijos, info
    info["aplicada"] = True
    cual = 0 if rng.random() < 0.5 else 1
    nuevo, k, intentos = mutar(hijos[cual])
    info.update(hijo=cual, gen=k, intentos=intentos)
    salida = hijos.copy()
    salida[cual] = nuevo
    return salida, info


def paso_generacion(poblacion, ev: Evaluador, rng: np.random.Generator, guardar_traza: bool = False):
    fits = np.array([ev(ind)["fitness"] for ind in poblacion])
    idx, giros, probs = ruleta(fits, rng)
    p1, p2 = poblacion[idx[0]], poblacion[idx[1]]

    def fit_of(orden):
        return ev(orden)["fitness"]

    h1, t1 = cruce_sx(p1, p2, fit_of)
    h2, t2 = cruce_sx(p2, p1, fit_of)
    hijos, mut = mutacion_local_swap(np.array([h1, h2]), rng, fit_of)
    orden = np.argsort(fits)[::-1]
    nueva = [poblacion[i] for i in orden[: POP_SIZE - 2]] + [hijos[0], hijos[1]]
    traza = None
    if guardar_traza:
        for paso in t1 + t2:
            if paso["cmax"] is None:
                paso["cmax"] = ev(paso["hijo"])["cmax"]
        traza = {
            "padres": idx,
            "giros": giros,
            "probs": probs.tolist(),
            "sx1": t1,
            "sx2": t2,
            "mut": mut,
            "hijos": [hijos[0].tolist(), hijos[1].tolist()],
            "salen": [int(i) for i in orden[POP_SIZE - 2 :]],
            "cmax_hijos": [ev(hijos[0])["cmax"], ev(hijos[1])["cmax"]],
        }
    return nueva, traza


def correr(seed: int = SEED, generaciones: int = G_MAX, n_orders: int = N_ORDERS, n_stages: int = N_STAGES):
    t_busqueda = time.perf_counter()
    inst = generar_instancia(seed, n_stages, n_orders)
    ev = Evaluador(inst)
    rng = np.random.default_rng(seed)
    poblacion = [rng.permutation(n_orders) for _ in range(POP_SIZE)]
    inicial = [ev(ind) for ind in poblacion]
    cmax0 = [r["cmax"] for r in inicial]
    poblacion, traza = paso_generacion(poblacion, ev, rng, guardar_traza=True)
    # Completar Cmax de la traza del cruce, que se llenó dentro de paso_generacion.
    gen1 = [ev(ind)["cmax"] for ind in poblacion]
    historial = [{"generacion": 0, "mejor": int(min(cmax0)), "media": float(np.mean(cmax0))}]
    historial.append({"generacion": 1, "mejor": int(min(gen1)), "media": float(np.mean(gen1))})
    primera_mutacion = None
    for g in range(2, generaciones + 1):
        poblacion, tr_g = paso_generacion(poblacion, ev, rng, guardar_traza=primera_mutacion is None)
        if primera_mutacion is None and tr_g["mut"]["aplicada"]:
            primera_mutacion = {"generacion": g, **tr_g}
        vals = [ev(ind)["cmax"] for ind in poblacion]
        historial.append({"generacion": g, "mejor": int(min(vals)), "media": float(np.mean(vals))})
    mejor = min((ev(ind) for ind in poblacion), key=lambda r: r["cmax"])
    peor0 = max(inicial, key=lambda r: r["cmax"])
    mejor0 = min(inicial, key=lambda r: r["cmax"])
    segundos_busqueda = time.perf_counter() - t_busqueda
    certificados = {}
    for nombre, seq in {
        "mejor_inicial": mejor0["seq"],
        "peor_inicial": peor0["seq"],
        "hijo_1": traza["hijos"][0],
        "hijo_2": traza["hijos"][1],
        "mejor_final": mejor["seq"],
    }.items():
        certificados[nombre] = ev(seq, con_horario=True)
    return {
        "instancia": inst,
        "evaluador": ev,
        "inicial": inicial,
        "traza": traza,
        "primera_mutacion": primera_mutacion,
        "poblacion_final": [list(map(int, ind)) for ind in poblacion],
        "historial": historial,
        "mejor_final": mejor,
        "mejor0": mejor0,
        "peor0": peor0,
        "certificados": certificados,
        "evaluaciones": len(ev.cache),
        "segundos_busqueda": segundos_busqueda,
        "segundos": segundos_busqueda,
    }


def _perfil_ordenes(inst: Instancia) -> dict:
    """Tiempo medio de proceso de cada orden en cada etapa. El 0 es un salto."""
    perfiles = {}
    for nombre, trabajos in inst.orders.items():
        oi = int(nombre.split("-")[1])
        perfil = []
        for stage, tiempos in inst.process.items():
            presentes = [tiempos[j] for j in trabajos if tiempos[j] > 0]
            perfil.append(float(np.mean(presentes)) if presentes else 0.0)
        perfiles[oi] = perfil
    return perfiles


def tabla_disimilitud(inst: Instancia) -> dict:
    """Distancia euclídea entre perfiles, como compute_order_dissimilarity_table.

    Guarda cada par una sola vez, incluida la diagonal en cero, que es lo que
    recorre la ruleta del repositorio.
    """
    perfiles = _perfil_ordenes(inst)
    tabla = {}
    ids = list(perfiles)
    for i, a in enumerate(ids):
        for b in ids[i:]:
            tabla[(a, b)] = math.dist(perfiles[a], perfiles[b])
    return tabla


def _min_proceso(inst: Instancia, orden: int) -> int:
    trabajos = inst.orders[f"Order-{orden}"]
    return min(
        tiempos[j]
        for tiempos in inst.process.values()
        for j in trabajos
        if tiempos[j] > 0
    )


def _max_proceso(inst: Instancia, orden: int) -> int:
    trabajos = inst.orders[f"Order-{orden}"]
    return max(tiempos[j] for tiempos in inst.process.values() for j in trabajos)


def _atractivo(inst: Instancia, ordenes, azar: dict, criterio: str) -> dict:
    """Peso de cada orden para las destrucciones voraces.

    criterio 'min' favorece órdenes con algún proceso corto.
    criterio 'max' favorece órdenes con algún proceso largo.
    La fórmula es la de get_order_attractiveness, escrita sin reutilizar
    el mismo nombre para el diccionario y para el número aleatorio.
    """
    def factor(o):
        if criterio == "min":
            return 0.5 / _min_proceso(inst, o)
        return float(_max_proceso(inst, o))

    pesos = {o: azar[o] * factor(o) for o in ordenes}
    total = sum(pesos.values())
    return {o: p / total for o, p in pesos.items()}


def _elegir(rng: random.Random, pesos: dict):
    nombres = list(pesos)
    marcas = np.cumsum([pesos[n] for n in nombres])
    marcas = marcas / marcas[-1]
    i = int(np.searchsorted(marcas, rng.random(), side="right"))
    return nombres[min(i, len(nombres) - 1)]


class OperadoresALNS:
    """Seis destrucciones y cuatro reconstrucciones de src/opt/alns.py.

    Los nombres del repositorio quedan en `nombre_repo`. La ruleta y el
    peso usan r = 0,9. Si la destrucción es por bloque, la reconstrucción
    también lo es: esa es la regla de __choose_operators.
    """

    def __init__(self, inst: Instancia, ev: Evaluador, rng: random.Random):
        self.inst = inst
        self.ev = ev
        self.rng = rng
        self.disimilitud = tabla_disimilitud(inst)
        self.pesos_destruir = {n: [1.0, 0] for n in (
            "azar", "disimiles", "bloque", "cortas", "largas", "dos_colas",
        )}
        self.pesos_rearmar = {n: [1.0, 0] for n in ("azar", "voraz", "bloque", "ciclico")}
        self.repo_destruir = {
            "azar": "destroy_random_orders",
            "disimiles": "destroy_dissimilar_orders",
            "bloque": "destroy_block_orders",
            "cortas": "destroy_shortest_greedy",
            "largas": "destroy_longest_greedy",
            "dos_colas": "destroy_two_tails",
        }
        self.repo_rearmar = {
            "azar": "recreate_randomly",
            "voraz": "recreate_greedily",
            "bloque": "recreate_block",
            "ciclico": "recreate_cyclic",
        }

    def costo(self, seq) -> int:
        return int(self.ev(list(seq))["cmax"])

    def destruir(self, seq, nombre: str):
        seq = [int(x) for x in seq]
        if nombre == "azar":
            pos = sorted(self.rng.sample(range(len(seq)), min(4, len(seq) - 1)))
            return [seq[p] for p in pos], pos
        if nombre == "disimiles":
            return self._disimiles(seq)
        if nombre == "bloque":
            a, b = sorted(self.rng.sample(range(len(seq)), 2))
            if a == b:
                b = min(a + 1, len(seq) - 1)
                a = min(a, b)
            pos = list(range(a, b + 1))
            if len(pos) == len(seq):
                pos = pos[:-1]
            return [seq[p] for p in pos], pos
        if nombre == "cortas":
            return self._por_atractivo(seq, "min")
        if nombre == "largas":
            return self._por_atractivo(seq, "max")
        return self._dos_colas(seq)

    def _disimiles(self, seq):
        n = self.rng.randint(1, min(4, len(seq) - 1))
        pares = list(self.disimilitud)
        total = sum(self.disimilitud.values()) or 1.0
        elegidos = set()
        while len(elegidos) < n:
            marca = self.rng.random() * total
            acum = 0.0
            par = pares[-1]
            for candidato in pares:
                acum += self.disimilitud[candidato]
                if acum >= marca:
                    par = candidato
                    break
            elegidos.update(par)
            if len(elegidos) + 1 == n:
                resto = [o for o in seq if o not in elegidos]
                if resto:
                    elegidos.add(self.rng.choice(resto))
                break
        ordenes = [o for o in elegidos if o in seq][:n]
        return ordenes, [seq.index(o) for o in ordenes]

    def _por_atractivo(self, seq, criterio: str):
        n = self.rng.randint(2, len(seq) - 1)
        azar = {o: self.rng.random() for o in seq}
        pesos = _atractivo(self.inst, seq, azar, criterio)
        quitados = []
        while len(quitados) < n:
            o = _elegir(self.rng, {k: v for k, v in pesos.items() if k not in quitados})
            quitados.append(o)
        return quitados, [seq.index(o) for o in quitados]

    def _dos_colas(self, seq):
        n = self.rng.randint(1, len(seq) - 1)
        azar = {o: self.rng.random() for o in seq}
        pesos = _atractivo(self.inst, seq, azar, "min")
        quitados = []
        while len(quitados) < n:
            o = _elegir(self.rng, {k: v for k, v in pesos.items() if k not in quitados})
            quitados.append(o)
        izquierda, derecha = 0, len(quitados) - 1
        ordenado = []
        while izquierda <= derecha:
            ordenado.append(quitados[izquierda])
            izquierda += 1
            if izquierda <= derecha:
                ordenado.append(quitados[derecha])
                derecha -= 1
        return ordenado, [seq.index(o) for o in ordenado]

    def rearmar(self, seq, ordenes, posiciones, nombre: str):
        seq = [int(x) for x in seq]
        ordenes = [int(x) for x in ordenes]
        posiciones = [int(x) for x in posiciones]
        if nombre == "azar":
            nuevo = seq.copy()
            destinos = posiciones.copy()
            self.rng.shuffle(ordenes)
            self.rng.shuffle(destinos)
            for orden, pos in zip(ordenes, destinos):
                nuevo[pos] = orden
            return nuevo
        if nombre == "ciclico":
            nuevo = seq.copy()
            girados = posiciones[1:] + posiciones[:1]
            for orden, pos in zip(ordenes, girados):
                nuevo[pos] = orden
            return nuevo
        if nombre == "bloque":
            return self._bloque(seq, ordenes)
        return self._voraz(seq, ordenes, posiciones)

    def _bloque(self, seq, ordenes):
        resto = [o for o in seq if o not in ordenes]
        mejor, mejor_costo = seq, self.costo(seq)
        for i in range(len(resto) + 1):
            prueba = resto[:i] + ordenes + resto[i:]
            if prueba == seq:
                continue
            c = self.costo(prueba)
            if c < mejor_costo:
                mejor, mejor_costo = prueba, c
        return mejor

    def _voraz(self, seq, ordenes, posiciones):
        """Cada orden quitada prueba los huecos libres y se queda en el mejor.

        El repositorio exige, además, que el primer hueco libre sea la posición
        actual del orden y aborta si no lo es. Aquí se usa la posición real,
        así que la misma idea no se cae a mitad de la búsqueda.
        """
        nuevo = seq.copy()
        libres = set(posiciones)
        colocados = set()
        for orden in ordenes:
            if orden in colocados or orden not in nuevo:
                continue
            origen = nuevo.index(orden)
            if len(libres) <= 1:
                break
            mejor_pos, mejor_costo = origen, self.costo(nuevo)
            for pos in list(libres):
                if pos == origen:
                    continue
                prueba = nuevo.copy()
                prueba[origen], prueba[pos] = prueba[pos], prueba[origen]
                c = self.costo(prueba)
                if c < mejor_costo:
                    mejor_pos, mejor_costo = pos, c
            if mejor_pos != origen:
                otro = nuevo[mejor_pos]
                nuevo[mejor_pos], nuevo[origen] = nuevo[origen], nuevo[mejor_pos]
                colocados.add(otro)
                libres.discard(mejor_pos)
                libres.discard(origen)
            colocados.add(orden)
        return nuevo

    def actualizar_peso(self, tabla: dict, nombre: str, cmax: int, r: float = ALNS_R):
        score, usos = tabla[nombre]
        tabla[nombre] = [score * (1 - r) + r * ((1.0 / cmax) / (usos + 1)), usos + 1]


def correr_alns(inst: Instancia, ev: Evaluador, inicio, seed: int = SEED,
                iteraciones: int = ALNS_ITER, tiempo_limite: float = 1.0) -> dict:
    """ALNS sobre una lista. Arranca en `inicio` y repite `iteraciones` veces.

    La aceptación de una lista peor es la de __accept_criteria: si el cambio
    de makespan es delta, la probabilidad es 1 - exp(-(delta/costo + (t - T/2)^2)).
    En el repositorio t es el reloj de pared y T el tiempo del genético. Aquí t
    avanza con la iteración, de 0 a T, para que la misma semilla repita la
    misma decisión. T entra por tiempo_limite.
    """
    rng = random.Random(seed)
    op = OperadoresALNS(inst, ev, rng)
    actual = [int(x) for x in inicio]
    costo = op.costo(actual)
    mejor_seq, mejor = actual.copy(), costo
    historial = [{"iteracion": 0, "actual": costo, "mejor": mejor}]
    primera = None
    primer_cambio = None
    t0 = time.perf_counter()
    for k in range(1, iteraciones + 1):
        d_nombre = _elegir(rng, {n: max(p[0], 1e-12) for n, p in op.pesos_destruir.items()})
        r_nombre = "bloque" if d_nombre == "bloque" else _elegir(
            rng, {n: max(p[0], 1e-12) for n, p in op.pesos_rearmar.items()}
        )
        quitadas, posiciones = op.destruir(actual, d_nombre)
        candidata = op.rearmar(actual, quitadas, posiciones, r_nombre)
        if sorted(candidata) != list(range(inst.n_orders)):
            candidata = actual.copy()
        nuevo = op.costo(candidata)
        op.actualizar_peso(op.pesos_destruir, d_nombre, nuevo)
        op.actualizar_peso(op.pesos_rearmar, r_nombre, nuevo)
        delta = nuevo - costo
        aceptada = False
        if delta < 0:
            actual, costo = candidata, nuevo
            aceptada = True
            if nuevo < mejor:
                mejor, mejor_seq = nuevo, candidata.copy()
        else:
            transcurrido = (k / iteraciones) * tiempo_limite
            exponente = (delta / costo) + (transcurrido - tiempo_limite / 2) ** 2
            if rng.random() < 1 - math.exp(-exponente):
                actual, costo = candidata, nuevo
                aceptada = True
        if primera is None:
            primera = {
                "iteracion": k,
                "destruccion": d_nombre,
                "reconstruccion": r_nombre,
                "destruccion_repo": op.repo_destruir[d_nombre],
                "reconstruccion_repo": op.repo_rearmar[r_nombre],
                "quitadas": [int(x) for x in quitadas],
                "antes": historial[0]["actual"],
                "despues": int(nuevo),
                "aceptada": aceptada,
                "seq": [int(x) for x in candidata],
            }
        if primer_cambio is None and candidata != [int(x) for x in inicio]:
            primer_cambio = {
                "iteracion": k,
                "destruccion": d_nombre,
                "reconstruccion": r_nombre,
                "quitadas": [int(x) for x in quitadas],
                "seq": [int(x) for x in candidata],
                "cmax": int(nuevo),
                "aceptada": aceptada,
            }
        historial.append({"iteracion": k, "actual": int(costo), "mejor": int(mejor)})
    return {
        "inicio": [int(x) for x in inicio],
        "mejor_seq": [int(x) for x in mejor_seq],
        "mejor_cmax": int(mejor),
        "actual_seq": [int(x) for x in actual],
        "actual_cmax": int(costo),
        "primera": primera,
        "primer_cambio": primer_cambio,
        "historial": historial,
        "iteraciones": iteraciones,
        "segundos": time.perf_counter() - t0,
        "pesos_destruir": {n: [round(p[0], 6), p[1]] for n, p in op.pesos_destruir.items()},
        "pesos_rearmar": {n: [round(p[0], 6), p[1]] for n, p in op.pesos_rearmar.items()},
        "repo_destruir": op.repo_destruir,
        "repo_rearmar": op.repo_rearmar,
    }


def comparar(seed: int = SEED, iteraciones: int = ALNS_ITER) -> dict:
    """Genético y ALNS en la planta de `seed`, más la fila publicada donde el genético gana.

    La ALNS sale del mejor cromosoma de la población inicial del genético.
    En la semilla 2025 los dos makespan quedan en 83. El caso 50 × 6 no se
    vuelve a correr: se cita de las tablas III y V.
    """
    ga = correr(seed)
    alns = correr_alns(
        ga["instancia"], ga["evaluador"], ga["mejor0"]["seq"],
        seed=seed, iteraciones=iteraciones, tiempo_limite=1.0,
    )
    cert = ga["evaluador"](alns["mejor_seq"], con_horario=True)
    alns["cmax_cp"] = cert["cmax_cp"]
    alns["estado"] = cert["estado"]
    return {
        "ga": ga,
        "alns": alns,
        "tesis": TESIS_DONDE_GANA_EL_GENETICO,
        "tiempo_referencia": TIEMPO_BUSQUEDA_REFERENCIA,
    }
