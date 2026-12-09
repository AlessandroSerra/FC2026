import matplotlib.pyplot as plt
import numpy as np
import scienceplots

plt.style.use(["science", "notebook"])

phi = np.loadtxt("phi.txt")

L = 1  # m, lo stesso valore usato nel codice C
N = phi.shape[0]
x = np.linspace(0, L, N)

# prima figura: mappa 2D con equipotenziali
fig, ax = plt.subplots(figsize=(7, 6))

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
