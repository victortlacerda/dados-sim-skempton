# Efeito do B no PLAXIS SoilTest (campanha por planilha)

Usa a **campanha por planilha do `plaxis3d-automacao`** (`soiltest_campanha.py` + `plaxis_soiltest_auto.py`,
copiados **sem alteração** do commit d1b299f, validados no PLAXIS 3D 2024.2 real em 12/11/2026) e o seu
**executor externo** (`C:\Program Files\Bentley\Executor_externo_PLAXIS`). Nada da API foi reescrito.

## Como rodar
1. Abra o **PLAXIS 3D Input** com um projeto (pode ser novo) e o servidor de scripts na porta 10000.
2. Dois cliques em **`RODAR_B_SOILTEST.bat`**. Digite a senha do servidor uma vez.
3. Ao final aparecem: o B lido de volta em cada material, a tabela PLAXIS × Python e o **teste-chave**.

Saída: `soiltest_saida/campanha_<data>/` (um CSV por ensaio, `campanha_resumo.csv`, `relatorio.html`,
`comparacao_B.csv`, `fig4_plaxis_x_python.png`), mais `materiais_lidos.csv` e uma cópia da figura em `03-efeito-B`.
`COMPARAR_DE_NOVO.bat` refaz só a comparação, sem rodar o PLAXIS.

## O que roda (26 ensaios)
| Planilha | Conteúdo |
|---|---|
| `materiais_B.csv` | MC (E' 10 MPa, ν' 0,25, c' 0,1, φ' 25,38°, ψ 0) e MCC (λ 0,20, κ 0,04, M 1,0, ν_ur 0,25, e_init pela NCL, PhiInter 25,38°), todos Undrained A, com `UndrainedNuDefinitionMethod` = "Skempton B based" e `SkemptonB` = 0,90 / 0,95 / 0,98 / 1,00 / 0,999; mais `MC_Bpadrao` (ν_u padrão 0,495) |
| `campanha_B.csv` | triaxial CU, σ'3 = 100 kPa isotrópico, ε_a até 15 %, 500 passos; MCC com OCR 1, 2, 4, 8 (modo OCR da campanha: σ'p = OCR × σ'y0) |

## O que ainda é teste (e como o resultado responde)
- **Nomes `UndrainedNuDefinitionMethod` e `SkemptonB`.** Vêm da referência de comandos do PLAXIS 2D 2024.2; nunca
  foram usados nas suas automações. Se o 3D usar outro nome, o log mostra `[ERR] atributo ... nao existe`, e o
  `materiais_lidos.csv` mostra o que ficou gravado.
- **Se o SoilTest respeita o B do material.** A sua referência (passo 6) viu que o resultado do SoilTest não muda entre
  Drained e Undrained A. O **teste-chave** no fim responde: no MC, Δu_f(B = 0,90)/Δu_f(B = 1) deve dar ≈ 0,93.
  Se der 1,00, o SoilTest ignora o B do material e o estudo do B precisa ir para um modelo de elemento no PLAXIS 3D
  (que usa o Kw/n do material), não para o SoilTest.
- **OCR no MCC.** A comparação testa as duas leituras do σ'p (p'c = OCR × 100 e p'c pela elipse com K0nc).
- **B = 1,00.** Se o PLAXIS recusar 1,00, o caso 0,999 serve de referência.

A pasta `../plaxis/` (primeira tentativa, API reescrita à mão) está obsoleta.
