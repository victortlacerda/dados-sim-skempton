# 03-plaxis-soiltest — CU no PLAXIS SoilTest (substitui a pasta 03-plaxis)

Usa o SoilTest automático **validado** do repositório `victortlacerda/plaxis3d-automacao` (pasta `soiltest/`,
commit d1b299f, PLAXIS 3D 2024.2). `plaxis_soiltest_auto.py` e `soiltest_campanha.py` são cópias sem nenhuma
alteração; este estudo só entra com as duas planilhas e um lançador.

## Rodar
1. **RODAR_SOILTEST.bat**: abre o PLAXIS 3D Input com o servidor na porta 10000 (senha lida de
   `geo-dados-sim\senha_plaxis.txt` só para a variável de ambiente), pede para clicar em Continue na licença,
   cria os 5 materiais da planilha, roda a campanha e, no fim, a análise.
2. **ANALISAR.bat**: refaz só a análise da campanha mais recente (ou `ANALISAR.bat <pasta da campanha>`).

Feche o PLAXIS 2D antes (lote dos taludes): mesma porta e mesma licença.

## Arquivos
| Arquivo | O que é |
|---|---|
| `materiais_skempton.csv` | 5 materiais Undrained (A): MC, HS, HS small, Soft Soil e MCC, com a argila do `02-A-modelos` |
| `campanha_skempton.csv` | 34 linhas = 44 curvas CU, ε_a até 20 %, 200 passos: CIU NA em 50/100/200 kPa; CK0U NA; CIU e CK0U com OCR 2, 4 e 8 |
| `rodar_campanha_skempton.py` | conecta no Input, cria projeto vazio e chama o `main()` da campanha com as planilhas acima |
| `analisar_skempton.py` | Su, Af, p'f/p'0, (q/p')máx; SoilTest × Python; Af × OCR; Su/σ'v0 × OCR (SHANSEP); trajetórias Cambridge e MIT (Lambe) |

## Saída
`soiltest_saida\campanha_<data>\`: `relatorio.html`, `campanha_resumo.csv`, um CSV por curva
(`eps_a_pct; ev_pct; q_kPa; p_kPa; sig_a_kPa; sig_r_kPa; du_kPa`) e, em `analise_skempton\`,
`resumo_cu.csv`, `comparacao_python.csv`, `shansep.csv` e `figuras\`.

## Limitações (do SoilTest validado)
- **SSC não entra**: o script validado mapeia MC, LE, HS, HS small, MCC e Soft Soil. O SSC continua só no Python.
- **MC sem OCR**: o SoilTest não deixa pré-adensar o MC (no MC o OCR não muda nada mesmo).
- **Extensão e B manual** ainda não estão no script validado.
- CK0U: no SoilTest a pressão da planilha é σ'3 (horizontal); σ'v0 = σ'3/K0. A análise normaliza por σ'v0 lido da curva.
- Testado antes de enviar só no mock do repositório (`tests/mock/rodar_ferramenta.py`): 34 linhas, 44 curvas,
  0 linhas não executadas. Os avisos de `gammaUnsat`/`K0nc` no mock são limitação do mock.
