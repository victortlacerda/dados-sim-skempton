# -*- coding: utf-8 -*-
"""Roda a campanha CU do estudo de Skempton pelo soiltest_campanha.py (validado no PLAXIS 3D 2024.2).

Nao muda nada do codigo validado: conecta no PLAXIS 3D Input, abre um projeto vazio e chama o main() da
campanha apontando para as planilhas deste estudo. Os dois arquivos validados (plaxis_soiltest_auto.py e
soiltest_campanha.py) sao copias do repositorio victortlacerda/plaxis3d-automacao, pasta soiltest/ (commit d1b299f).

Uso (Python do PLAXIS):  python rodar_campanha_skempton.py [porta_input]
Senha: variavel de ambiente PLAXIS_PASSWORD (o RODAR_SOILTEST.bat le do senha_plaxis.txt).
Saida: soiltest_saida/campanha_<data>/ (relatorio.html, campanha_resumo.csv, CSV de cada curva, log.txt).
"""
import os
import sys
import traceback

AQUI = os.path.dirname(os.path.abspath(__file__))
PORTA = int(sys.argv[1]) if len(sys.argv) > 1 else 10000


def main():
    senha = os.environ.get("PLAXIS_PASSWORD")
    if not senha:
        print("Defina PLAXIS_PASSWORD (o RODAR_SOILTEST.bat faz isso).")
        return 1
    from plxscripting.easy import new_server
    try:
        s_i, g_i = new_server("localhost", PORTA, password=senha)
    except Exception as e:
        print("Nao conectei no PLAXIS 3D Input na porta {}: {}".format(PORTA, e))
        print("Confira se o Input abriu com o servidor de scripts e se voce clicou em Continue na licenca.")
        return 1
    # Primeiro o projeto: sem projeto aberto, qualquer consulta ao g_i da "No active project".
    try:
        s_i.new()                   # projeto vazio: os materiais vem da planilha
    except Exception as e:
        print("Nao consegui criar um projeto novo no Input: {}".format(e))
        print("Se o erro fala em senha (decrypt), ha outro PLAXIS 3D aberto com outra senha: feche todos e rode de novo.")
        return 1
    print("Conectado ao PLAXIS 3D Input na porta {}; projeto novo criado.".format(PORTA))

    cam = os.path.join(AQUI, "soiltest_campanha.py")
    ns = {"__name__": "campanha_skempton", "__file__": cam, "__builtins__": __builtins__, "g_i": g_i, "s_i": s_i}
    with open(cam, "rb") as f:
        exec(compile(f.read(), cam, "exec"), ns, ns)
    ns["PLANILHA_ENSAIOS"] = os.path.join(AQUI, "campanha_skempton.csv")
    ns["PLANILHA_MATERIAIS"] = os.path.join(AQUI, "materiais_skempton.csv")
    ns["ATUALIZAR_EXISTENTES"] = True
    ns["FECHAR_SOILTEST"] = True
    return ns["main"]()


if __name__ == "__main__":
    try:
        sys.exit(main() or 0)
    except Exception:
        print(traceback.format_exc())
        sys.exit(1)
