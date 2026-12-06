import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import os, sim_b as s

OUT = os.path.dirname(os.path.abspath(__file__))
curves = np.load(os.path.join(OUT, "curves.npy"), allow_pickle=True).item()
BL = s.B_LIST
CAT = ["#1566d1", "#f47230", "#00b894", "#f2a600", "#ee7fac"]       # casos (azul do usuário no slot 1)
SEQ = ["#84b9f3", "#6aabf1", "#519ced", "#338ced", "#257de0", "#2370cd", "#1b64be", "#0f4a96", "#0e3d7e"]
INK, INK2, GRID = "#191919", "#666666", "#e7e7e7"
plt.rcParams.update({"font.size": 9, "axes.edgecolor": "#c2c2c2", "axes.labelcolor": INK2,
                     "xtick.color": INK2, "ytick.color": INK2, "axes.grid": True, "grid.color": GRID,
                     "grid.linewidth": 0.6, "axes.spines.top": False, "axes.spines.right": False,
                     "legend.frameon": False, "lines.linewidth": 2, "savefig.dpi": 200})
NOTE = "Simulação: CIU, p'0 = 100 kPa, Undrained A com Kw/n = B/(1−B)·K' (formulação do PLAXIS), solver próprio em Python"


def summ(name, B):
    return s.summarize(curves[name][B])


names = list(curves)

# ---------- Figura 1: Su e Δu normalizados × B ----------
fig, ax = plt.subplots(1, 2, figsize=(9, 3.6))
for k, n in enumerate(names):
    su1, du1 = summ(n, 1.0)["Su"], summ(n, 1.0)["du_f"]
    ax[0].plot(BL, [summ(n, b)["Su"] / su1 for b in BL], "-o", ms=4, color=CAT[k], label=n)
    ax[1].plot(BL, [summ(n, b)["du_f"] / du1 for b in BL], "-o", ms=4, color=CAT[k], label=n)
ax[0].set(xlabel="B de Skempton", ylabel="Su(B) / Su(B = 1)", title="(a) Resistência não drenada")
ax[1].set(xlabel="B de Skempton", ylabel="Δu_f(B) / Δu_f(B = 1)", title="(b) Poropressão na ruptura")
for a in ax:
    a.axhline(1, color="#c2c2c2", lw=1); a.axvline(0.95, color=INK2, lw=0.8, ls=":")
    a.text(0.951, a.get_ylim()[0], " B = 0,95", color=INK2, fontsize=7, va="bottom")
    a.title.set_color(INK); a.title.set_fontsize(10)
ax[1].legend(loc="lower right", fontsize=8)
fig.text(0.01, 0.005, NOTE, fontsize=6.5, color=INK2)
fig.tight_layout(rect=(0, 0.03, 1, 1)); fig.savefig(os.path.join(OUT, "fig1_Su_du_x_B.png")); plt.close(fig)

# ---------- Figura 2: trajetórias MIT (Lambe) e Cambridge ----------
fig, ax = plt.subplots(1, 2, figsize=(9, 3.8))
sel = {0.90: SEQ[0], 0.95: SEQ[4], 1.00: SEQ[-1]}
sty = {"MCC OCR = 1": "-", "MCC OCR = 8": "--"}
for n, ls in sty.items():
    for b, c in sel.items():
        e1, p, q, u, ev = curves[n][b].T
        sig1 = p + 2 * q / 3; sig3 = p - q / 3
        ax[0].plot((sig1 + sig3) / 2, q / 2, ls, color=c, lw=1.6)
        ax[1].plot(p, q, ls, color=c, lw=1.6)
pp = np.linspace(0, 450, 50)
ax[1].plot(pp, s.M * pp, color=INK2, lw=0.8); ax[1].text(250, s.M * 250 - 30, "CSL", color=INK2, fontsize=7)
phi = np.radians(s.PHI_MC)
ax[0].plot(pp, np.sin(phi) * pp, color=INK2, lw=0.8); ax[0].text(380, np.sin(phi) * 380 - 14, "Kf", color=INK2, fontsize=7)
ax[0].set(xlabel="s' = (σ'1 + σ'3)/2 (kPa)", ylabel="t = (σ1 − σ3)/2 (kPa)", title="(a) MIT (Lambe)", xlim=(0, 420), ylim=(0, 175))
ax[1].set(xlabel="p' (kPa)", ylabel="q (kPa)", title="(b) Cambridge", xlim=(0, 420), ylim=(0, 340))
for a in ax: a.title.set_color(INK); a.title.set_fontsize(10)
from matplotlib.lines import Line2D
h = [Line2D([], [], color=c, label=f"B = {b:.2f}".replace(".", ",")) for b, c in sel.items()]
h += [Line2D([], [], color=INK2, ls=ls, label=n) for n, ls in sty.items()]
ax[1].legend(handles=h, fontsize=7, loc="center right")
fig.text(0.01, 0.005, NOTE, fontsize=6.5, color=INK2)
fig.tight_layout(rect=(0, 0.03, 1, 1)); fig.savefig(os.path.join(OUT, "fig2_trajetorias_MIT_Cambridge.png")); plt.close(fig)

# ---------- Figura 3: Δu × ε1 por caso ----------
fig, ax = plt.subplots(1, 3, figsize=(10, 3.4))
for a, n in zip(ax, ["MC (ψ = 0)", "MCC OCR = 1", "MCC OCR = 8"]):
    for b, c in zip(BL, SEQ):
        e1, p, q, u, ev = curves[n][b].T
        a.plot(e1 * 100, u, color=c, lw=1.4, label=f"{b:.2f}".replace(".", ","))
    a.set(xlabel="ε1 (%)", ylabel="Δu (kPa)", title=n); a.title.set_color(INK); a.title.set_fontsize(10)
ax[2].legend(title="B", fontsize=7, title_fontsize=7, ncol=2, loc="upper right")
fig.text(0.01, 0.005, NOTE, fontsize=6.5, color=INK2)
fig.tight_layout(rect=(0, 0.04, 1, 1)); fig.savefig(os.path.join(OUT, "fig3_du_x_eps1.png")); plt.close(fig)
print("ok")
