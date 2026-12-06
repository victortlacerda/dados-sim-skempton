# -*- coding: utf-8 -*-
"""
Estudo do B de Skempton no PLAXIS SoilTest, pela campanha por planilha ja validada do plaxis3d-automacao.

Rodado pelo RODAR_B_SOILTEST.bat (abre o PLAXIS 3D com a senha certa e conecta direto) ou pelo executor externo.
1. Roda soiltest_campanha.py (copia sem alteracao do plaxis3d-automacao) com materiais_B.csv e campanha_B.csv.
2. Le de volta no Input o SkemptonB, nu_u e Kw/n de cada material (materiais_lidos.csv).
3. Compara com o solver em Python (comparar_b.py).
"""
import csv, getpass, os, sys, traceback

AQUI = os.path.dirname(os.path.abspath(__file__))

if not os.environ.get("PLAXIS_PASSWORD"):
    os.environ["PLAXIS_PASSWORD"] = getpass.getpass(
        "Senha do servidor de scripts do PLAXIS (a mesma do Input; usada em cada SoilTest): ")

# 0. conexao: pelo executor externo (g_i e s_i ja existem) ou direta (RODAR_B_SOILTEST.bat, que abre o
#    PLAXIS 3D com a senha do senha_plaxis.txt). Em qualquer caso, cria o projeto vazio ANTES de consultar o g_i
#    (sem projeto o PLAXIS responde "No active project").
if "g_i" not in globals() or globals().get("g_i") is None:
    from plxscripting.easy import new_server
    _porta = int(os.environ.get("PLAXIS_PORTA", "10000"))
    print("Conectando ao PLAXIS 3D Input em localhost:{} ...".format(_porta))
    s_i, g_i = new_server("localhost", _porta, password=os.environ["PLAXIS_PASSWORD"])
else:
    s_i, g_i = globals()["s_i"], globals()["g_i"]
try:
    s_i.new()
except Exception as _e:
    print("Nao consegui criar um projeto novo no Input: {}".format(_e))
    print("Se fala em senha (decrypt): ha um PLAXIS 3D aberto com outra senha. Feche todos e rode o RODAR_B_SOILTEST.bat.")
    sys.exit(1)

# 1. campanha validada, com as planilhas deste estudo
cam = os.path.join(AQUI, "soiltest_campanha.py")
ns = {"__name__": "campanha_B", "__file__": cam, "__builtins__": __builtins__, "g_i": g_i, "s_i": s_i}
with open(cam, "rb") as f:
    exec(compile(f.read(), cam, "exec"), ns, ns)
ns["PLANILHA_ENSAIOS"] = os.path.join(AQUI, "campanha_B.csv")
ns["PLANILHA_MATERIAIS"] = os.path.join(AQUI, "materiais_B.csv")
ns["ATUALIZAR_EXISTENTES"] = True      # rodar de novo regrava os parametros da planilha
ns["main"]()

# 2. o que o Input guardou de fato em cada material
gi = g_i
lidos = []
for lista in ("Soils", "Materials"):
    try:
        for m in getattr(gi, lista):
            ident = str(getattr(m.Identification, "value", m.Identification))
            if not (ident.startswith("MC_B") or ident.startswith("MCC_OCR")):
                continue
            reg = {"material": ident}
            for k in ("SoilModel", "DrainageType", "UndrainedNuDefinitionMethod", "SkemptonB", "nuUEquivalent", "Kwn"):
                try:
                    reg[k] = getattr(getattr(m, k), "value", getattr(m, k))
                except Exception:
                    reg[k] = "?"
            lidos.append(reg)
        if lidos:
            break
    except Exception:
        pass
if lidos:
    with open(os.path.join(AQUI, "materiais_lidos.csv"), "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(lidos[0]), delimiter=";")
        w.writeheader()
        w.writerows(lidos)
    print("\nB lido no Input:")
    for r in lidos:
        print("  {:<18} B = {:<8} nu_u = {:<8} Kw/n = {}".format(r["material"], r["SkemptonB"], r["nuUEquivalent"], r["Kwn"]))

# 3. comparacao com o Python
try:
    sys.path.insert(0, AQUI)
    import comparar_b
    comparar_b.main()
except Exception:
    print("\nA comparacao falhou (os ensaios ja estao salvos). Rode depois: python comparar_b.py")
    traceback.print_exc()
