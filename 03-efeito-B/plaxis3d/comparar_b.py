# -*- coding: utf-8 -*-
"""
Compara os triaxiais CU do SoilTest (saida da campanha) com o solver em Python (../sim_b.py).

Uso:  python comparar_b.py [pasta_da_campanha]
      sem argumento: usa a campanha mais recente em soiltest_saida/.
Saida na pasta da campanha: comparacao_B.csv e fig4_plaxis_x_python.png (e copia da figura em 03-efeito-B).
"""
import csv, glob, math, os, re, shutil, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(AQUI))
import sim_b as S  # noqa: E402


# O PLAXIS limita nu_u a 0,499: com nu' = 0,25, B = 1,00 e 0,999 viram B = 0,9967 (medido em 04/12/2026).
B_MAX = S.B_from_nuu(0.499, S.NU)
# SoilTest, MCC, adensamento isotropico: p'c = 0,910 x sigma'p (PreconsolidationPressure), medido nos OCR 2, 4 e 8.
FATOR_PC_SOILTEST = 0.910


def pc_de_sigma_v(sv, M):
    """p'c da elipse do MCC que passa pelo estado (sigma'v, K0nc*sigma'v), com K0nc = 1 - sen(phi_cs)."""
    k0 = 1 - 3 * M / (6 + M)            # sen(phi_cs) = 3M/(6+M)
    p, q = sv * (1 + 2 * k0) / 3, sv * (1 - k0)
    return p + q * q / (M * M * p)


def caso_do_nome(nome):
    m = re.match(r"(MCC?)_(?:OCR(\d+)_)?B(\w+)$", nome)
    if not m:
        return None
    modelo, ocr, tag = m.group(1), int(m.group(2) or 1), m.group(3)
    B = S.B_from_nuu(0.495, S.NU) if tag == "padrao" else float("0." + tag[1:]) if tag.startswith("0") else int(tag) / 100
    return modelo, ocr, min(B, B_MAX), tag


def ler_curva(cam):
    with open(cam, encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f, delimiter=";"))
    g = lambda k: [float(str(r[k]).replace(",", ".")) for r in rows]
    return {"e1": g("eps_a_pct"), "p": g("p_kPa"), "q": g("q_kPa"), "du": g("du_kPa")}


def ultima_campanha():
    pastas = sorted(glob.glob(os.path.join(AQUI, "soiltest_saida", "campanha_*")))
    return pastas[-1] if pastas else None


def main(pasta=None):
    pasta = pasta or ultima_campanha()
    if not pasta or not os.path.isdir(pasta):
        print("Nenhuma pasta de campanha encontrada.")
        return 1
    curvas = {}
    for cam in glob.glob(os.path.join(pasta, "*", "*", "triaxial_CU_100kPa.csv")):
        mat = os.path.basename(os.path.dirname(os.path.dirname(cam)))
        if caso_do_nome(mat):
            curvas[mat] = ler_curva(cam)
    if not curvas:
        print("Nenhuma curva triaxial_CU_100kPa.csv em", pasta)
        return 1

    linhas = []
    for mat in sorted(curvas):
        modelo, ocr, B, tag = caso_do_nome(mat)
        c = curvas[mat]
        i = max(range(len(c["q"])), key=lambda j: c["q"][j])
        su_pl, du_pl = c["q"][i] / 2, c["du"][i]
        hips = {}
        if modelo == "MC":
            hips["-"] = S.run_mc(B)
        else:
            if ocr == 1:
                hips["NA"] = S.run_mcc(B, 1)
            else:
                v0 = S.v_inicial(ocr * S.P0)   # e_init da planilha
                hips["p'c = 0,910 sigma'p (SoilTest)"] = S._mcc(B, FATOR_PC_SOILTEST * ocr * S.P0, v0)
                hips["p'c = OCR x 100 (isotropico)"] = S._mcc(B, ocr * S.P0, v0)
        for h, r in hips.items():
            s = S.summarize(r)
            linhas.append({"material": mat, "modelo": modelo, "OCR": ocr, "B": round(B, 4), "hipotese": h,
                           "Su_plaxis": round(su_pl, 2), "Su_python": round(s["Su"], 2),
                           "erro_Su_pct": round(100 * (su_pl / s["Su"] - 1), 2),
                           "du_plaxis": round(du_pl, 2), "du_python": round(s["du_f"], 2),
                           "erro_du_pct": round(100 * (du_pl / s["du_f"] - 1), 2) if abs(s["du_f"]) > 1e-6 else ""})
    saida = os.path.join(pasta, "comparacao_B.csv")
    with open(saida, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(linhas[0]), delimiter=";")
        w.writeheader()
        w.writerows(linhas)

    print("\n{:<18}{:<32}{:>9}{:>9}{:>8}{:>9}{:>9}{:>8}".format(
        "material", "hipotese", "Su PLX", "Su Py", "erro%", "du PLX", "du Py", "erro%"))
    for l in linhas:
        print("{:<18}{:<32}{:>9}{:>9}{:>8}{:>9}{:>9}{:>8}".format(
            l["material"], l["hipotese"][:31], l["Su_plaxis"], l["Su_python"], l["erro_Su_pct"],
            l["du_plaxis"], l["du_python"], l["erro_du_pct"]))

    # O SoilTest respeita o SkemptonB do material? No MC, du_f(0,90)/du_f(1,00) deve dar ~0,93.
    ref = curvas.get("MC_B100") or curvas.get("MC_B0999")
    if "MC_B090" in curvas and ref:
        a = curvas["MC_B090"]; ia = max(range(len(a["q"])), key=lambda j: a["q"][j])
        ib = max(range(len(ref["q"])), key=lambda j: ref["q"][j])
        razao = a["du"][ia] / ref["du"][ib]
        print("\nTESTE-CHAVE: du_f(MC, B=0,90) / du_f(MC, B=1) = {:.3f}  (esperado ~0,93)".format(razao))
        print("  -> " + ("o SoilTest USA o B do material." if razao < 0.97 else
                         "o SoilTest NAO usa o B do material (resultado igual para todos os B). Ver LEIA-ME."))
    print("\nTabela: " + saida)

    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        from matplotlib.lines import Line2D
    except ImportError:
        print("matplotlib indisponivel: figura nao gerada.")
        return 0
    fig, ax = plt.subplots(1, 2, figsize=(10, 4))
    cores = {"090": "#84b9f3", "100": "#0e3d7e", "0999": "#0e3d7e"}
    for mat in ("MC_B090", "MC_B100", "MCC_OCR1_B090", "MCC_OCR1_B100", "MCC_OCR8_B090", "MCC_OCR8_B100"):
        if mat not in curvas:
            continue
        modelo, ocr, B, tag = caso_do_nome(mat)
        c, cor = curvas[mat], cores.get(tag, "#338ced")
        r = S.run_mc(B) if modelo == "MC" else (S.run_mcc(B, 1) if ocr == 1 else
                                                S._mcc(B, FATOR_PC_SOILTEST * ocr * S.P0, S.v_inicial(ocr * S.P0)))
        ax[0].plot(c["p"], c["q"], "o", ms=2, color=cor, alpha=0.6)
        ax[0].plot(r[:, 1], r[:, 2], "-", color=cor, lw=1.3)
        ax[1].plot(c["e1"], c["du"], "o", ms=2, color=cor, alpha=0.6)
        ax[1].plot(r[:, 0] * 100, r[:, 3], "-", color=cor, lw=1.3)
    ax[0].set(xlabel="p' (kPa)", ylabel="q (kPa)", title="Cambridge")
    ax[1].set(xlabel="eps1 (%)", ylabel="du (kPa)", title="Poropressao")
    ax[1].legend(handles=[Line2D([], [], color=cores["090"], label="B = 0,90"), Line2D([], [], color=cores["100"], label="B = 1,00"),
                          Line2D([], [], color="gray", ls="", marker="o", label="PLAXIS SoilTest"),
                          Line2D([], [], color="gray", label="Python (sim_b)")], frameon=False, fontsize=8)
    for a in ax:
        a.grid(color="#e7e7e7")
        a.spines["top"].set_visible(False)
        a.spines["right"].set_visible(False)
    fig.tight_layout()
    fig_cam = os.path.join(pasta, "fig4_plaxis_x_python.png")
    fig.savefig(fig_cam, dpi=200)
    shutil.copy(fig_cam, os.path.join(os.path.dirname(AQUI), "fig4_plaxis_x_python.png"))
    print("Figura: " + fig_cam)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else None))
