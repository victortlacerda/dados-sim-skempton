# -*- coding: utf-8 -*-
"""Figura 5: efeito do B medido no PLAXIS SoilTest (resumo_plaxis_B.json, gerado da campanha de 04/12/2026)."""
import json, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
AQUI = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(AQUI, "resumo_plaxis_B.json"), encoding="utf-8"))
CAT = ["#1566d1", "#f47230", "#00b894", "#f2a600", "#ee7fac"]
INK2 = "#666666"
plt.rcParams.update({"font.size": 9, "axes.edgecolor": "#c2c2c2", "axes.labelcolor": INK2, "xtick.color": INK2,
                     "ytick.color": INK2, "legend.frameon": False})
fig, ax = plt.subplots(1, 3, figsize=(12, 3.7))
for k, (caso, v) in enumerate(d.items()):
    ts = ["090", "095", "098", "100"]
    B = [v[t]["B"] for t in ts]
    ax[0].plot(B, [v[t]["Su_r"] for t in ts], "-o", ms=4, color=CAT[k], label=caso)
    ax[1].plot(B, [v[t]["duf_r"] for t in ts], "-o", ms=4, color=CAT[k], label=caso)
    ax[2].plot(B, [v[t]["du15_r"] for t in ts], "-o", ms=4, color=CAT[k], label=caso)
tit = ["(a) Su / Su(B máx.)", "(b) Δu no q máx. / Δu(B máx.)", "(c) Δu em ε1 = 15 % / Δu(B máx.)"]
for a, t in zip(ax, tit):
    a.set_title(t, fontsize=10, color="#191919")
    a.set_xlabel("B de Skempton (entrada no PLAXIS)")
    a.axhline(1, color="#c2c2c2", lw=1)
    a.axvline(0.95, color=INK2, lw=0.8, ls=":")
    a.grid(color="#e7e7e7", lw=0.6)
    a.spines["top"].set_visible(False); a.spines["right"].set_visible(False)
ax[2].set_ylim(ax[1].get_ylim())
ax[0].legend(fontsize=8)
fig.text(0.01, 0.01, "PLAXIS 3D 2024.2 SoilTest, CU isotrópico a 100 kPa, Undrained A com SkemptonB do material. "
         "B máx. = 0,9967 (ν_u limitado a 0,499). MCC: OCR pelo σ'p do SoilTest.", fontsize=6.5, color=INK2)
fig.tight_layout(rect=(0, 0.04, 1, 1))
fig.savefig(os.path.join(os.path.dirname(AQUI), "fig5_efeito_B_plaxis.png"), dpi=200)
print("ok")
