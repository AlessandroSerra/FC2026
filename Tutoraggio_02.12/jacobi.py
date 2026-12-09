import time

import matplotlib.pyplot as plt
import numpy as np
import scienceplots
from numba import njit

plt.style.use(["science", "notebook"])


def initCharge(q, N, h):
    rho = np.zeros((N, N))

    # carica puntiforme al centro: densità = carica / area della cella
    rho[N // 2, N // 2] = q / h**2

    return rho


@njit(cache=True)
def stepJacobi(phi_old, rho, N, h, eps0):

    # i bordi restano a 0 (Dirichlet) perché il ciclo parte da 1 e finisce a N - 2
    phi_new = phi_old.copy()

    for i in range(1, N - 1):
        for j in range(1, N - 1):
            phi_new[i, j] = 0.25 * (
                phi_old[i - 1, j]
                + phi_old[i + 1, j]
                + phi_old[i, j - 1]
                + phi_old[i, j + 1]
                + h**2 * rho[i, j] / eps0
            )

    return phi_new


def Solve(rho, N, h, eps0, N_iter, tresh):

    phi = np.zeros((N, N))

    for n in range(1, N_iter + 1):
        phi_new = stepJacobi(phi, rho, N, h, eps0)

        deltaPhi = np.abs(phi_new - phi)
        phi = phi_new

        if np.max(deltaPhi) < tresh:
            print(f"Convergenza raggiunta dopo {n} iterazioni")
            break
    else:
        print(f"Convergenza NON raggiunta dopo {N_iter} iterazioni")

    return phi


########################
# costanti & parametri #
########################

L = 1  # m
h = 0.02  # m
N = int(L / h) + 1  # N dispari: così esiste un punto esattamente al centro

# unità adimensionali: phi è misurato in unità di q/eps0
q = 1
eps0 = 1

N_iter = 100000
thresh = 1e-7

x = np.arange(N) * h

rho = initCharge(q, N, h)

# NOTE: la prima chiamata include il tempo di compilazione di numba
t_start = time.perf_counter()
phi = Solve(rho, N, h, eps0, N_iter, thresh)
print(f"Tempo di calcolo: {time.perf_counter() - t_start:.2f} s")


fig, ax = plt.subplots(1, figsize=(7, 6))

im = ax.imshow(phi, origin="lower", extent=(0, L, 0, L), cmap="inferno")
ax.contour(x, x, phi, levels=15, colors="white", linewidths=0.5)  # equipotenziali
fig.colorbar(im, ax=ax, label="$\\phi$ [$q/\\varepsilon_0$]")
ax.set_xlabel("x [m]")
ax.set_ylabel("y [m]")
ax.set_title("Potenziale di una Carica Puntiforme")

fig.tight_layout()

# seconda figura: wireplot 3D del potenziale
X, Y = np.meshgrid(x, x)  # X[i, j] = x[j], Y[i, j] = x[i], coerente con phi[i, j]

fig3d = plt.figure(figsize=(8, 6))
ax3d = fig3d.add_subplot(projection="3d")

# rstride e cstride: disegna una linea ogni 4 punti, altrimenti il grafico è illeggibile
ax3d.plot_wireframe(X, Y, phi, rstride=4, cstride=4, color="C0", linewidth=0.6)

ax3d.set_xlabel("x [m]")
ax3d.set_ylabel("y [m]")
ax3d.set_zlabel("$\\phi$ [$q/\\varepsilon_0$]")
ax3d.set_title("Potenziale di una Carica Puntiforme (3D)")
ax3d.view_init(elev=30, azim=-60)  # angolo di visuale, da modificare a piacere

fig3d.tight_layout()

plt.show()
