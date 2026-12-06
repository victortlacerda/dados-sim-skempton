import sys, json, csv
sys.path.insert(0,'.')
from cu_modelos import *
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
g = strain_grid()
COL = {"MC":"#1566d1","MCC":"#f47230","HS":"#00b894","HSsmall":"#f2a600","SSC":"#ee7fac"}
LS = {"MC":"-","MCC":"--","HS":"-","HSsmall":":","SSC":"-."}
runs = {}
rows = []
for p0 in (50.0,100.0,200.0):
    rs = [run_mc(p0,g), run_mcc(p0,g), run_hs(p0,g), run_hs(p0,g,small=True), run_ssc(p0)]
    runs[p0] = rs
    for r in rs: rows.append(summarize(r))
ssc_rates = [run_ssc(100.0, v) for v in (0.01, 0.1, 1.0, 10.0, 100.0)]
for r,v in zip(ssc_rates,(0.01,0.1,1,10,100)):
    s = summarize(r); s["model"]=f"SSC {v:g}%/h"; rows.append(s)
with open('resumo_cu.csv','w',newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader()
    for s in rows: w.writerow({k:(round(float(v),4) if not isinstance(v,str) else v) for k,v in s.items()})
for s in rows: print(f"{s['model']:14s} p0={s['p0']:5.0f} Su/p0={s['Su_p0']:.3f} Af={s['Af']:.3f} p'f/p0={s['pf']/s['p0']:.3f} eaf={s['eaf']:.2f}% ea_MC={s['ea_mc']:.2f}% A(0.1%)={s['A_01pct']:.3f} A(1%)={s['A_1pct']:.3f}")
print("MCC analítico:", mcc_analytic(100.0))

plt.rcParams.update({"font.size":10,"axes.spines.top":False,"axes.spines.right":False,
                     "axes.grid":True,"grid.color":"#e6e6e6","grid.linewidth":0.6,"axes.edgecolor":"#999"})
fig, ax = plt.subplots(2,2, figsize=(12,9.5))
a = ax[0,0]
pp = np.linspace(0,210,10)
a.plot(pp, MC_M*pp, color="#666", lw=1, label=f"Ruptura MC / LEC (M = {MC_M:.2f})")

for p0 in (50.,100.,200.):
    a.plot([p0,p0+70],[0,210], color="#ccc", lw=0.8, ls=(0,(4,3)), label="TTS (3:1)" if p0==50 else None)
    for r in runs[p0]:
        a.plot(r["p"], r["q"], color=COL[r["model"]], ls=LS[r["model"]], lw=2, label=r["model"] if p0==100 else None)
a.set_xlim(0,215); a.set_ylim(0,215); a.set_xlabel("p' (kPa)"); a.set_ylabel("q (kPa)")
a.set_title("Trajetórias de tensões efetivas, p'0 = 50, 100, 200 kPa", loc="left")
a.legend(frameon=False, loc="upper left")
R = runs[100.]
for k,(a,key,yl) in enumerate([(ax[0,1],"q","q (kPa)"),(ax[1,0],"du","Δu (kPa)")]):
    for r in R:
        a.plot(r["ea"]*100, r[key], color=COL[r["model"]], ls=LS[r["model"]], lw=2)
        if r["model"]=="HSsmall": continue
        a.annotate("HS = HSsmall" if r["model"]=="HS" else r["model"], (20, r[key][-1] + (2.5 if (key=="q" and r["model"]=="HS") else (-2.5 if (key=="q" and r["model"]=="SSC") else 0))), xytext=(4,0), textcoords="offset points", va="center", color="#191919", fontsize=9)
    a.set_xlim(0,25); a.set_xlabel("ε_a (%)"); a.set_ylabel(yl)
ax[0,1].set_title("Tensão desviadora, p'0 = 100 kPa", loc="left")
ax[1,0].set_title("Excesso de poropressão, p'0 = 100 kPa", loc="left")
a = ax[1,1]
for r in R:
    m = r["ea"]>=1e-6
    a.semilogx(r["ea"][m]*100, r["A"][m], color=COL[r["model"]], ls=LS[r["model"]], lw=2, label=r["model"])
    s = summarize(r); i = int(np.nanargmax(r["q"]))
    a.plot(r["ea"][i]*100, r["A"][i], 'o', ms=8, color=COL[r["model"]], mec="white", mew=2)
a.axhline(1/3, color="#666", lw=0.8); a.text(1.2e-4, 0.35, "A = 1/3 (elástico isotrópico)", color="#444")
a.set_xlabel("ε_a (%)  [log]"); a.set_ylabel("A de Skempton"); a.set_ylim(0,1.2)
a.set_title("A × ε_a (● = ruptura, q máx.)", loc="left"); a.legend(frameon=False, loc="upper left")
fig.tight_layout(); fig.savefig("figuras/cu_5modelos.png", dpi=160)

fig, ax = plt.subplots(1,2, figsize=(12,4.6))
cols = ["#d6e4f7","#9dbfec","#5b93dc","#1566d1","#0b3f86"]
for r,c,v in zip(ssc_rates, cols, (0.01,0.1,1,10,100)):
    ax[0].plot(r["p"], r["q"], color=c, lw=2, label=f"{v:g} %/h")
    ax[1].plot(r["ea"]*100, r["q"], color=c, lw=2, label=f"{v:g} %/h")
ax[0].plot(pp, MC_M*pp, color="#666", lw=1)
rm = runs[100.][1]; ax[0].plot(rm["p"], rm["q"], color="#f47230", ls="--", lw=1.5, label="MCC")
ax[1].plot(rm["ea"]*100, rm["q"], color="#f47230", ls="--", lw=1.5, label="MCC")
ax[0].set_xlim(40,105); ax[0].set_ylim(0,105); ax[0].set_xlabel("p' (kPa)"); ax[0].set_ylabel("q (kPa)")
ax[1].set_xlabel("ε_a (%)"); ax[1].set_ylabel("q (kPa)"); ax[1].set_xlim(0,20)
ax[0].set_title("SSC: efeito da velocidade (p'0 = 100 kPa)", loc="left"); ax[0].legend(frameon=False, title="ε̇_a")
ax[1].set_title("q × ε_a", loc="left")
fig.tight_layout(); fig.savefig("figuras/cu_ssc_velocidade.png", dpi=160)
