# -*- coding: utf-8 -*-
"""Le a saida da campanha SoilTest (soiltest_saida/campanha_*/) e calcula, para cada curva CU:
Su, Af, p'f/p'0, eps_a na ruptura e (q/p')max; compara com o modelo de ponto em Python (02-A-modelos/cu_modelos.py)
e gera as figuras do estudo.

Uso:  python analisar_skempton.py [pasta_da_campanha]     (sem argumento: a campanha mais recente)
Saidas na pasta da campanha, subpasta analise_skempton/:
  resumo_cu.csv, comparacao_python.csv, shansep.csv e figuras/*.png
"""
import csv
import glob
import json
import math
import os
import sys

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "02-A-modelos"))

COR = {"MC": "#1566d1", "MCC": "#f47230", "HS": "#00b894", "HSsmall": "#f2a600", "SS": "#6a4ce2"}
TRACO = {"MC": "-", "MCC": "--", "HS": "-", "HSsmall": ":", "SS": "-."}
MODELOS = ["MC", "SS", "MCC", "HS", "HSsmall"]


def ler_curva(cam):
    with open(cam, encoding="utf-8") as f:
        rows = list(csv.DictReader(f, delimiter=";"))
    d = {k: np.array([float(str(r[k]).replace(",", ".")) for r in rows]) for k in rows[0] if k != "passo"}
    return d


def resumir(cam, meta):
    d = ler_curva(cam)
    p, du, ea = d["p_kPa"], d["du_kPa"], d["eps_a_pct"]
    sa, sr = d["sig_a_kPa"], d["sig_r_kPa"]
    # O q_kPa do SoilTest e |sig'a - sig'r|: no CK0U com K0 > 1 (OCR 4 e 8) o sig'v inicial e menor que o
    # sig'h e o q comeca negativo. Usa o q com sinal, senao o Af sai errado.
    q = sa - sr
    d["q_kPa"] = q
    i = int(np.argmax(q))
    dq = q[i] - q[0]
    with np.errstate(divide="ignore", invalid="ignore"):
        eta = q / p
    pre = meta.get("preadensamento") or {}
    ocr = float(pre.get("valor") or 1) if pre.get("modo") == "OCR" else 1.0
    cons = meta.get("consolidacao") or {}
    r = dict(modelo=meta.get("modelo"), linha=meta.get("linha_planilha"), curva=os.path.basename(cam)[9:-4],
             consolidacao="K0" if cons.get("tipo") == "K0" else "iso", K0=cons.get("K0_usado") or "", OCR=ocr,
             sv0=sa[0], sh0=sr[0], p0=p[0], q0=q[0], Su=q[i] / 2, Su_sv0=q[i] / 2 / sa[0], Su_p0=q[i] / 2 / p[0],
             Af=(du[i] - du[0]) / dq if abs(dq) > 1e-9 else float("nan"), pf_p0=p[i] / p[0], eaf_pct=ea[i],
             q_ainda_subindo=bool(i >= len(q) - 2), eta_max=float(np.nanmax(eta[1:])), du_f=du[i] - du[0], n=len(q))
    return r, d


def coletar(pasta):
    out = []
    for js in sorted(glob.glob(os.path.join(pasta, "*", "*_triaxial", "resumo.json"))):
        meta = json.load(open(js, encoding="utf-8"))
        for cam in sorted(glob.glob(os.path.join(os.path.dirname(js), "triaxial_CU_*.csv"))):
            try:
                r, d = resumir(cam, meta)
                out.append((r, d))
            except Exception as e:
                print("[aviso] {}: {}".format(cam, e))
    return out


def estilo():
    plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True,
                         "grid.color": "#e6e6e6", "grid.linewidth": 0.6, "axes.edgecolor": "#999"})


def gravar(cam, linhas):
    if not linhas:
        return
    with open(cam, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(linhas[0]), delimiter=";")
        w.writeheader()
        for l in linhas:
            w.writerow({k: (round(v, 4) if isinstance(v, float) else v) for k, v in l.items()})


def main(argv):
    if argv:
        pasta = argv[0]
    else:
        cands = sorted(glob.glob(os.path.join(AQUI, "soiltest_saida", "campanha_*")))
        if not cands:
            print("Nenhuma campanha em soiltest_saida/. Rode o RODAR_SOILTEST.bat primeiro.")
            return 1
        pasta = cands[-1]
    dados = coletar(pasta)
    if not dados:
        print("Nenhuma curva CU em {}".format(pasta))
        return 1
    dest = os.path.join(pasta, "analise_skempton")
    figs = os.path.join(dest, "figuras")
    os.makedirs(figs, exist_ok=True)
    gravar(os.path.join(dest, "resumo_cu.csv"), [r for r, _ in dados])
    print("{} curvas CU em {}".format(len(dados), pasta))
    for r, _ in dados:
        print("  {:8s} {:3s} OCR {:3.0f} {:12s} Su/sv0 {:.3f}  Af {:.3f}  p'f/p'0 {:.3f}  ea_f {:5.1f}%{}".format(
            r["modelo"], r["consolidacao"], r["OCR"], r["curva"], r["Su_sv0"], r["Af"], r["pf_p0"], r["eaf_pct"],
            "  (q ainda subindo)" if r["q_ainda_subindo"] else ""))
    estilo()

    # 1. SoilTest x Python (CIU, OCR 1)
    comp = []
    try:
        import cu_modelos as cm
        g = cm.strain_grid(800, 800)
        fig, ax = plt.subplots(1, 2, figsize=(12, 4.8))
        for r, d in dados:
            if r["consolidacao"] != "iso" or r["OCR"] != 1 or r["modelo"] == "SS":
                continue
            f = {"MC": cm.run_mc, "MCC": cm.run_mcc, "HS": cm.run_hs,
                 "HSsmall": lambda p, gg: cm.run_hs(p, gg, small=True)}[r["modelo"]]
            py = f(r["p0"], g)
            sp = cm.summarize(py)
            comp.append(dict(modelo=r["modelo"], p0=r["p0"], Su_soiltest=r["Su"], Su_python=float(sp["Su"]),
                             erro_Su_pct=100 * (r["Su"] / float(sp["Su"]) - 1), Af_soiltest=r["Af"], Af_python=float(sp["Af"]),
                             pf_p0_soiltest=r["pf_p0"], pf_p0_python=float(sp["pf"]) / r["p0"]))
            if abs(r["p0"] - 100) < 1:
                m = r["modelo"]
                ax[0].plot(d["p_kPa"], d["q_kPa"], color=COR[m], ls=TRACO[m], lw=2.2, label=m + " SoilTest")
                ax[0].plot(py["p"], py["q"], color=COR[m], lw=1, alpha=0.6, marker="o", ms=2, markevery=60, label=m + " Python")
                ax[1].plot(d["eps_a_pct"], d["q_kPa"], color=COR[m], ls=TRACO[m], lw=2.2)
                ax[1].plot(py["ea"] * 100, py["q"], color=COR[m], lw=1, alpha=0.6, marker="o", ms=2, markevery=60)
        pp = np.linspace(0, 110, 5)
        ax[0].plot(pp, cm.MC_M * pp, color="#666", lw=1, label="Ruptura MC / LEC")
        ax[0].set_xlim(0, 110); ax[0].set_ylim(0, 110)
        ax[0].set_xlabel("p' (kPa)"); ax[0].set_ylabel("q (kPa)")
        ax[0].set_title("CIU, OCR 1, p'0 = 100 kPa: SoilTest (grosso) × Python (fino com ●)", loc="left")
        ax[0].legend(frameon=False, fontsize=7, ncol=2, loc="upper left")
        ax[1].set_xlabel("εa (%)"); ax[1].set_ylabel("q (kPa)"); ax[1].set_title("q × εa", loc="left")
        fig.tight_layout(); fig.savefig(os.path.join(figs, "01_soiltest_x_python.png"), dpi=160); plt.close(fig)
    except ImportError as e:
        print("[aviso] cu_modelos.py nao encontrado ({}); comparacao com o Python pulada".format(e))
    gravar(os.path.join(dest, "comparacao_python.csv"), comp)
    if comp:
        print("\nSoilTest × Python (CIU, OCR 1):")
        for c in comp:
            print("  {:8s} p0 {:5.0f}  Su {:7.2f} × {:7.2f} ({:+.1f}%)  Af {:.3f} × {:.3f}".format(
                c["modelo"], c["p0"], c["Su_soiltest"], c["Su_python"], c["erro_Su_pct"], c["Af_soiltest"], c["Af_python"]))

    # 2. trajetorias por OCR (Cambridge e MIT (Lambe)), p'0/sigma'3 = 100 kPa
    for cons in ("iso", "K0"):
        fig, ax = plt.subplots(2, len(MODELOS), figsize=(4 * len(MODELOS), 7.5))
        tem = False
        for j, m in enumerate(MODELOS):
            sel = sorted([(r, d) for r, d in dados if r["modelo"] == m and r["consolidacao"] == cons
                          and r["curva"] == "CU_100kPa"], key=lambda x: x[0]["OCR"])
            for r, d in sel:
                tem = True
                cor = plt.cm.Blues(0.35 + 0.15 * math.log2(r["OCR"]))
                ax[0, j].plot(d["p_kPa"], d["q_kPa"], color=cor, lw=1.8, label="OCR {:g}".format(r["OCR"]))
                s1, s3 = d["sig_a_kPa"], d["sig_r_kPa"]
                ax[1, j].plot((s1 + s3) / 2, (s1 - s3) / 2, color=cor, lw=1.8)
            ax[0, j].set_title(m, loc="left")
            ax[0, j].set_xlabel("p' (kPa)"); ax[1, j].set_xlabel("s' = (σ'1+σ'3)/2 (kPa)")
            if sel:
                ax[0, j].legend(frameon=False, fontsize=8)
        ax[0, 0].set_ylabel("q (kPa)  [Cambridge]"); ax[1, 0].set_ylabel("t = (σ1−σ3)/2 (kPa)  [MIT (Lambe)]")
        if tem:
            fig.suptitle("Trajetórias de tensões efetivas, {}, σ'3 = 100 kPa no adensamento".format(
                "CIU" if cons == "iso" else "CK0U"), x=0.01, ha="left")
            fig.tight_layout(); fig.savefig(os.path.join(figs, "02_trajetorias_{}.png".format(cons)), dpi=140)
        plt.close(fig)

    # 3. Af x OCR e Su/sigma'v0 x OCR (SHANSEP)
    fig, ax = plt.subplots(1, 3, figsize=(17, 4.8))
    shansep = []
    for k, cons in enumerate(("iso", "K0")):
        for m in MODELOS:
            sel = sorted([r for r, _ in dados if r["modelo"] == m and r["consolidacao"] == cons and r["curva"] == "CU_100kPa"],
                         key=lambda r: r["OCR"])
            if not sel:
                continue
            o = np.array([r["OCR"] for r in sel]); a = np.array([r["Af"] for r in sel]); s = np.array([r["Su_sv0"] for r in sel])
            ax[k].semilogx(o, a, color=COR[m], ls=TRACO[m], lw=2, marker="o", ms=6, mec="white", mew=1.5, label=m)
            if cons == "K0":
                ax[2].loglog(o, s, color=COR[m], ls=TRACO[m], lw=2, marker="o", ms=6, mec="white", mew=1.5, label=m)
                if len(o) > 1:
                    mm, ln_s = np.polyfit(np.log(o), np.log(s), 1)
                    shansep.append(dict(modelo=m, S=math.exp(ln_s), m=mm, Su_sv0_NA=float(s[0])))
        ax[k].axhline(1 / 3, color="#666", lw=0.8)
        ax[k].set_xticks([1, 2, 4, 8]); ax[k].set_xticklabels(["1", "2", "4", "8"])
        ax[k].set_xlabel("OCR"); ax[k].set_ylabel("Af")
        ax[k].set_title("Af × OCR ({})".format("CIU" if cons == "iso" else "CK0U"), loc="left")
    oo = np.array([1, 8])
    ax[2].loglog(oo, 0.22 * oo ** 0.8, color="#666", lw=1, ls="--", label="Ladd & Foott: 0,22·OCR^0,8")
    ax[2].set_xlabel("OCR"); ax[2].set_ylabel("Su/σ'v0"); ax[2].set_title("Su/σ'v0 × OCR (CK0U)", loc="left")
    for a in ax:
        if a.get_legend_handles_labels()[0]:
            a.legend(frameon=False, fontsize=8)
    fig.tight_layout(); fig.savefig(os.path.join(figs, "03_Af_Su_x_OCR.png"), dpi=150); plt.close(fig)
    gravar(os.path.join(dest, "shansep.csv"), shansep)
    print("\nSaida: {}".format(dest))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
