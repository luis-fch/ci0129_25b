"""
Este modulo implementa los algoritmos de búsqueda en anchura (BFS) y voraz (Greedy) para el juego del 8-puzzle.
"""

import heapq
import random
import time
from collections import deque

GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)
MOVES = {"U": -3, "D": 3, "L": -1, "R": 1}

VALIDS = {
    0: ("D", "R"),
    1: ("D", "L", "R"),
    2: ("D", "L"),
    3: ("U", "D", "R"),
    4: ("U", "D", "L", "R"),
    5: ("U", "D", "L"),
    6: ("U", "R"),
    7: ("U", "L", "R"),
    8: ("U", "L"),
}


def vecinos(s):
    """
    Genera los estados vecinos del estado dado.

    :param s: Estado actual como una tupla de 9 elementos.
    """
    z = s.index(0)
    for a in VALIDS[z]:
        nz = z + MOVES[a]
        if a == "L" and z % 3 == 0:
            continue
        if a == "R" and z % 3 == 2:
            continue
        s2 = list(s)
        s2[z], s2[nz] = s2[nz], s2[z]
        yield tuple(s2)


# Heurísticas


def h_misplaced(s):
    """
    Heurística de piezas fuera de lugar.

    :param s: Estado actual como una tupla de 9 elementos.
    """
    return sum(1 for i, v in enumerate(s) if v != 0 and v != GOAL[i])


def h_manhattan(s):
    """
    Heurística de distancia Manhattan.

    :param s: Estado actual como una tupla de 9 elementos.
    """
    dist = 0
    for i, v in enumerate(s):
        if v == 0:
            continue
        r, c = divmod(i, 3)
        gr, gc = divmod(GOAL.index(v), 3)
        dist += abs(r - gr) + abs(c - gc)
    return dist


def bfs(start):
    """
    Búsqueda en anchura (BFS) para encontrar el camino desde el estado inicial hasta el estado objetivo.

    :param start: Estado inicial como una tupla de 9 elementos.
    """
    t0 = time.perf_counter()
    frontier = deque([start])
    padres = {start: None}
    while frontier:
        s = frontier.popleft()
        if s == GOAL:
            return time.perf_counter() - t0, reconstruir(padres, s), s
        for sn in vecinos(s):
            if sn not in padres:
                padres[sn] = s
                frontier.append(sn)
    return None, None, None


def greedy(start, h=h_manhattan):
    """
    BFS voraz (Greedy) para encontrar el camino desde el estado inicial hasta el estado objetivo.
    """
    t0 = time.perf_counter()
    pq = [(h(start), start)]
    padres = {start: None}
    while pq:
        _, s = heapq.heappop(pq)
        if s == GOAL:
            return time.perf_counter() - t0, reconstruir(padres, s), s
        for sn in vecinos(s):
            if sn not in padres:
                padres[sn] = s
                heapq.heappush(pq, (h(sn), sn))
    return None, None, None


def reconstruir(padres, s):
    """
    Reconstruye el camino desde el estado inicial hasta el estado objetivo usando el diccionario de padres.

    :param padres: Diccionario que mapea cada estado a su estado padre.
    :param s: Estado objetivo como una tupla de 9 elementos.
    """
    camino = []
    while padres[s] is not None:
        camino.append(s)
        s = padres[s]
    camino.append(s)
    camino.reverse()
    return camino


def random_state(moves=20):
    """
    Genera un estado aleatorio a partir del estado objetivo aplicando un número de movimientos.

    :param moves: Número de movimientos aleatorios a aplicar.
    """
    s = list(GOAL)
    for _ in range(moves):
        s = random.choice(list(vecinos(tuple(s))))
    return tuple(s)


if __name__ == "__main__":
    start = random_state(10)
    print("Estado inicial:", start)

    t_bfs, sol_bfs, final_bfs = bfs(start)
    print("\n--- BFS ---")
    print("Tiempo:", t_bfs)
    print("Pasos:", len(sol_bfs) - 1 if sol_bfs else None)
    print("Estado final:", final_bfs)

    t_greedy, sol_greedy, final_greedy = greedy(start, h_manhattan)
    print("\n--- Greedy (Manhattan) ---")
    print("Tiempo:", t_greedy)
    print("Pasos:", len(sol_greedy) - 1 if sol_greedy else None)
    print("Estado final:", final_greedy)
