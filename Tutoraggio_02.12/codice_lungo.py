import math
from numba import njit
from time import perf_counter


def somma(n):
    totale = 0.0
    for i in range(1, n + 1):
        totale += math.sin(i)
    return totale


@njit
def somma_numba(n):
    totale = 0.0
    for i in range(1, n + 1):
        totale += math.sin(i)
    return totale


N = 100_000_000

t_start = perf_counter()
print(f"Risultato della somma senza numba: {somma(N):.4f}")
t_end = perf_counter()

print(f"Tempo di run senza numba: {(t_end - t_start):.4f} secondi")

t_start = perf_counter()
print(f"Risultato della somma con numba: {somma_numba(N):.4f}")
t_end = perf_counter()

print(f"Tempo di run con numba: {(t_end - t_start):.4f} secondi")
