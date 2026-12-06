# Resultados: efeito do B de Skempton < 1 no triaxial CU (04/12/2026)

Série "Parâmetros de Skempton", item 3. Primeira rodada em Python (sem PLAXIS), reproduzindo a formulação do Undrained A do PLAXIS.
Os scripts originais (sim_b.py, figuras.py) ficaram no workspace de outra sessão e não estão nesta pasta — refazer na Fase 0 do ROADMAP.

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

Faixa estendida: com B = 0,5, Su sobe 20 % no MC e 12 % no MCC NA; Δu_f cai 40 % no MC. Sensibilidade a κ (NA, B = 0,90): κ = 0,02 → Su +0,7 %; 0,04 → +1,4 %; 0,08 → +2,4 %.

## Leitura
1. Su quase não muda entre 0,90 e 1,00 (≤ 3,4 % no MC; ≤ 1,4 % na argila NA; −0,6 % na PA). O erro é contra a segurança na NA e no MC e a favor na PA dilatante.
2. No PLAXIS o Kw/n é atrelado ao K' elástico: com B = 0,90 o fluido é 9 × mais rígido que o esqueleto elástico e ~45 × mais rígido que o esqueleto em compressão virgem.
3. Δu sente mais que o Su: no trecho elástico o A aparente vira B·A. Na PA dilatante (OCR = 8) o |Δu| negativo cai 44 % com B = 0,90.
4. Correção prática de laboratório: A = Δu/(B·Δq).
5. Limitação: o B do PLAXIS é constante; num corpo de prova real com ar o fluido endurece quando Δu sobe, e em solo rijo B < 1 mesmo saturado (Black & Lee, 1973).
