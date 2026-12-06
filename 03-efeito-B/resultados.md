# Resultados: efeito do B de Skempton < 1 no triaxial CU (04/12/2026)

Série "Parâmetros de Skempton", item 3. Primeira rodada em Python (sem PLAXIS), reproduzindo a formulação do Undrained A do PLAXIS.

## Formulação
- Fluido com rigidez finita: Kw/n = B/(1−B)·K', com K' = rigidez volumétrica efetiva no início do cisalhamento; Δu = (Kw/n)·Δεv.
- Relação B ↔ νu usada pelo PLAXIS: B = 3(νu − ν')/[(1 + νu)(1 − 2ν')]  ⇔  νu = [3ν' + B(1 − 2ν')]/[3 − B(1 − 2ν')].
- Ensaio: CIU, p'0 = 100 kPa, σ3 constante, ε1 até 15 %; Su = qmáx/2 até 15 %.
- Modelos: MC (φ' = 25,4°, ψ = 0, E' = 10 MPa, ν' = 0,25) e Modified Cam-Clay (λ = 0,20, κ = 0,04, M = 1,0, ν' = 0,25), OCR = 1, 2, 4, 8.
- B = 0,90; 0,92; 0,94; 0,95; 0,96; 0,97; 0,98; 0,99; 1,00.

## Achado de partida (importante para o PLAXIS)
O νu padrão do PLAXIS (0,495) já corresponde a B < 1: B ≈ 0,987 (ν' = 0,20), 0,983 (ν' = 0,25), 0,978 (ν' = 0,30). Com νu = 0,499, B ≈ 0,996–0,997. Para ter B = 1,00 "de verdade" no SoilTest, é preciso entrar o B manualmente (conferir o limite que a versão aceita).

## Resultados para B = 0,90 (relativos a B = 1,00)
| Caso | Su(B=1) | Su(0,90)/Su(1) | Δu_f(B=1) | Δu_f(0,90)/Δu_f(1) | A aparente (Δu/Δq) |
|---|---|---|---|---|---|
| MC (ψ = 0) | 50,0 kPa | 1,034 | 33,4 kPa | 0,93 | 0,333 → 0,300 (= B·1/3) |
| MCC OCR = 1 | 28,7 kPa | 1,014 | 61,7 kPa | 0,99 | 1,07 → 1,05 |
| MCC OCR = 2 | 50,0 kPa | 1,007 | 33,4 kPa | 0,98 | 0,33 → 0,33 |
| MCC OCR = 4 | 89,3 kPa | 1,005 | 21,2 kPa | 1,24 | 0,12 → 0,15 |
| MCC OCR = 8 | 155,5 kPa | 0,994 | −37,2 kPa | 0,56 | −0,12 → −0,07 |

Faixa estendida (contexto): com B = 0,5, Su sobe 20 % no MC e 12 % no MCC NA; Δu_f cai 40 % no MC. Sensibilidade a κ (NA, B = 0,90): κ = 0,02 → Su +0,7 %; 0,04 → +1,4 %; 0,08 → +2,4 %.

## Leitura
1. **Su quase não muda entre 0,90 e 1,00** (≤ 3,4 % no MC; ≤ 1,4 % na argila NA; −0,6 % na PA). O erro é contra a segurança na NA e no MC (Su maior) e a favor na PA dilatante.
2. **Por quê:** no PLAXIS o Kw/n é atrelado ao K' elástico. Com B = 0,90, o fluido é 9 × mais rígido que o esqueleto elástico e ~45 × mais rígido que o esqueleto em compressão virgem (λ/κ = 5). A contração plástica quase toda vira Δu; a variação de volume na ruptura fica em ~0,1 %.
3. **Δu sente mais que o Su:** no trecho elástico Δp' = (1 − B)·Δp, então o A aparente vira B·A (MC: 0,30 em vez de 1/3). Na PA dilatante (OCR = 8) o |Δu| negativo cai 44 % com B = 0,90 — é aí que o B < 0,95 estraga a medida.
4. **Correção prática de laboratório:** A = Δu/(B·Δq) recupera o A no trecho elástico.
5. **Limitação para discutir no artigo:** o B do PLAXIS é constante. Num corpo de prova real com bolhas de ar, o fluido endurece quando Δu sobe (Boyle/Henry), e em solo rijo B < 1 mesmo saturado (Black & Lee, 1973). O modelo não captura isso; vale uma variante com Kw/n dependente de Δu.

## Próximos passos
Ver `ROADMAP.md`.

---

# Conferência no PLAXIS SoilTest (campanha de 04/12/2026, 23h41)

26 triaxiais CU no PLAXIS 3D 2024.2 SoilTest, pela campanha por planilha do `plaxis3d-automacao` (pasta `plaxis3d/`).
Tabela completa: `plaxis3d/soiltest_saida/campanha_20261204_234105/comparacao_B.csv`; resumo: `plaxis3d/resumo_plaxis_B.json`.

## O que a rodada confirmou
1. **O SoilTest usa o B do material.** No MC, Δu_f(B = 0,90)/Δu_f(B máx.) = 0,933, igual à teoria (B·q/3).
2. **Kw/n = B/(1 − B)·K'0, exatamente.** MC: K' = E'/[3(1 − 2ν')] = 6 667 kPa → Kw/n = 60 000 kPa com B = 0,90 (lido no Input).
   MCC: K'0 = (1 + e_init)·p'0/κ, com o e_init do material e p'0 = 100 kPa (mesma conta do `sim_b.py`).
3. **B = 1,00 não existe no PLAXIS.** O ν_u fica limitado a 0,499; com ν' = 0,25 o maior B é **0,9967**. Entrar 1,00 ou 0,999 dá o mesmo ensaio.
   O padrão (ν_u = 0,495) equivale a B = 0,983.
4. **OCR no MCC do SoilTest.** O `PreconsolidationPressure` (σ'p) gera **p'c = 0,910·σ'p** no adensamento isotrópico
   (igual em OCR 2, 4 e 8; confirmado pelo primeiro escoamento). O "OCR" do SoilTest não é o OCR isotrópico:
   OCR_iso = 0,91 × OCR. A regra interna do PLAXIS ainda não foi identificada (equivaleria a K0nc ≈ 0,78 na elipse).
5. **O solver em Python reproduz o PLAXIS** (com p'c = 0,910·σ'p e o mesmo B):
   - MC e MCC OCR 1, 2, 4: Su com erro ≤ 0,3 %; curvas q e Δu inteiras dentro de 0,5 kPa.
   - MCC OCR 8: Su dentro de 0,65 %; depois do pico (lado seco) o Python fica até 1,5 % abaixo em q e ~5 kPa em Δu com B = 0,90 (pendência).

## Efeito do B medido no PLAXIS (relativo a B máx. = 0,9967)
| Caso | Su (B = 0,90) | Δu no q máx. | Δu em ε1 = 15 % | A aparente (0,90 → máx.) | εv na ruptura |
|---|---|---|---|---|---|
| MC | +3,3 % | −6,7 % | −6,7 % | 0,300 → 0,332 | 0,05 % |
| MCC OCR 1 | +1,7 % | −1,0 % | −1,0 % | 1,05 → 1,07 | 0,16 % |
| MCC OCR 2 | +0,8 % | −1,3 % | −1,3 % | 0,40 → 0,41 | 0,09 % |
| MCC OCR 4 | +0,7 % | +12,8 % | +1,1 % | 0,18 → 0,16 | 0,08 % |
| MCC OCR 8 | +0,2 % | −23 % | −1,1 % | −0,07 → −0,10 | 0,03 % |

## Leitura (revisa a primeira rodada)
- **Su:** o B entre 0,90 e 1 muda o Su no máximo 3,3 % (MC, o pior caso) e menos de 2 % no Cam-Clay. Com B ≥ 0,95, menos de 1,6 %.
- **Δu:** no fim do ensaio (ε1 = 15 %, perto do estado crítico) o efeito é ≤ 1 % em todo o Cam-Clay. Os −23 % (OCR 8) e +13 % (OCR 4) no q máx.
  vêm de o B **deslocar a deformação do pico** num trecho em que o Δu muda rápido; não são perda de poropressão. O −44 % da primeira rodada
  era desse artefato (Δu tirado no pico), e não deve ir para o artigo.
- **Por quê:** como o Kw/n do PLAXIS é atrelado ao K' **elástico**, mesmo com B = 0,90 o fluido é 9 × mais rígido que o esqueleto elástico
  e ~45 × mais rígido que o virgem. A variação de volume na ruptura fica abaixo de 0,2 %.
- **Consequência para o artigo:** pela formulação do PLAXIS, B ≥ 0,90 basta para Su e para o Δu no estado crítico. O efeito real de um corpo
  de prova mal saturado (fluido ar-água cuja rigidez cresce com Δu) não é representável no PLAXIS; ele vira a contribuição principal (Fase 3 do ROADMAP).
- **Métrica:** para PA dilatante, reportar Δu em ε1 fixo e na máxima razão q/p', não só no q máx.
