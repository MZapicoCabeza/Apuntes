"""Figura del Tema 6: fenómeno de Gibbs en la onda cuadrada bipolar (Examen Julio 2023 Datos, Ej. 1).

f0(x) = sgn(sin x), X0 = 2*pi, a(m) = 2/(j*pi*m) para m impar.
Suma parcial S_N(x) = (4/pi) * sum_{m impar <= N} sin(m x)/m para N = 5, 20, 100.

Ejecutar desde la raíz del proyecto:
    .venv/bin/python src/figuras/tema06_gibbs_examen.py
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

AZUL, ROSA, VERDE, GRIS = "#2563EB", "#E11D48", "#059669", "#64748B"
plt.rcParams.update({"font.family": "sans-serif", "font.size": 8, "axes.spines.top": False,
                     "axes.spines.right": False, "mathtext.fontset": "dejavusans"})


def suma_parcial(x, N):
    k = np.arange(1, N + 1, 2)
    return (4 / np.pi) * np.sin(np.outer(x, k)) @ (1 / k)


def main():
    salida = Path(__file__).with_suffix(".pdf")
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.3, 2.3), gridspec_kw={"width_ratios": [1.35, 1]})
    estilos = [(5, AZUL, "-"), (20, ROSA, "--"), (100, VERDE, ":")]

    x = np.linspace(-np.pi, np.pi, 4001)
    ax1.plot(x, np.sign(np.sin(x)), color=GRIS, lw=0.8, label="$f_0(x)$")
    for N, c, ls in estilos:
        ax1.plot(x, suma_parcial(x, N), color=c, ls=ls, lw=1.1, label=f"$N={N}$")
    ax1.axhline(1.179, color=GRIS, lw=0.5, ls=(0, (1, 2)))
    ax1.set_xticks([-np.pi, -np.pi / 2, 0, np.pi / 2, np.pi], [r"$-\pi$", r"$-\pi/2$", "0", r"$\pi/2$", r"$\pi$"])
    ax1.set_yticks([-1, 0, 1, 1.179], ["$-1$", "0", "1", "1,179"])
    ax1.set_xlabel("$x$")
    ax1.set_title("Sumas parciales $f_{0N}(x)$ en un periodo", fontsize=8)
    ax1.legend(fontsize=6.5, loc="lower right", frameon=False, ncol=2)

    xz = np.linspace(-0.05, 0.8, 4001)
    ax2.plot(xz, np.sign(xz), color=GRIS, lw=0.8)
    for N, c, ls in estilos:
        ax2.plot(xz, suma_parcial(xz, N), color=c, ls=ls, lw=1.1)
    ax2.axhline(1.179, color=GRIS, lw=0.5, ls=(0, (1, 2)))
    ax2.set_xlim(-0.05, 0.8)
    ax2.set_xticks([0, 0.2, 0.4, 0.6, 0.8], ["0", "0,2", "0,4", "0,6", "0,8"])
    ax2.set_ylim(0.6, 1.25)
    ax2.set_yticks([0.8, 1, 1.179], ["0,8", "1", "1,179"])
    ax2.set_xlabel("$x$")
    ax2.set_title("Detalle junto al salto en $x=0$", fontsize=8)

    fig.tight_layout()
    fig.savefig(salida)
    print(f"Guardado {salida}")


if __name__ == "__main__":
    main()
