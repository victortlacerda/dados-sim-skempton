# Resultados no PLAXIS SoilTest (04/12/2026)

Duas campanhas no PLAXIS 3D 2024.2, com o SoilTest automático validado (`plaxis3d-automacao/soiltest`, commit d1b299f):

- `03-plaxis-soiltest/soiltest_saida/campanha_20261204_234407`: A por modelo, 34 linhas e 44 curvas CU (MC, HS, HS small, Soft Soil, MCC; CIU e CK0U; OCR 1, 2, 4, 8). Nenhum erro de material. O único aviso foi `K0NC` somente leitura no HS (o PLAXIS usou o automático, 1 − sen φ' = 0,577, o mesmo valor da planilha).
- `03-efeito-B/plaxis3d/soiltest_saida/campanha_20261204_234105`: efeito do B, 26 curvas (MC e MCC com OCR 1 a 8 e B de 0,90 a 1,00). Nenhum erro.

Mesma argila do Python: φ' = 25°, c' = 0,1 kPa, ψ = 0, λ* = 0,10, κ* = 0,02, νur = 0,20, Undrained (A) com νu padrão.
A análise foi refeita com q com sinal (σ'a − σ'r). O `q_kPa` do SoilTest vem sem sinal, o que distorcia o Af no CK0U com OCR 4 e 8.

## 1. SoilTest × Python (CIU, OCR 1)
| Modelo | Su SoilTest × Python | Af SoilTest × Python |
|---|---|---|
| MC | +0,5 a +0,9 % | 0,329 × 0,333 |
| MCC | +0,2 % | 1,084 × 1,087 |
| HS small | +1,1 a +1,3 % | 0,752 × 0,697 |
| HS | +4,1 % | 0,711 × 0,697 |

- A normalização se confirma: 50, 100 e 200 kPa dão o mesmo Su/p'0 e o mesmo Af (diferença até 0,3 %).
- O MC dá Af = 0,329 e não 1/3, porque o νu padrão de 0,495 equivale a B ≈ 0,987 e, no trecho elástico, A = B/3. É a mesma conclusão do estudo do B.
- Os 4 % do HS vêm do cap: o PLAXIS calcula α e β internamente, e o Python usa a fórmula fechada. O Af do HS small (0,75 × 0,70) sugere uma dilatância contrátil própria do HS small (ver item 3).

## 2. Argila NA: o A ≠ 1/3 confirmado no PLAXIS
| Modelo | Su/p'0 CIU | Af CIU | Su/σ'v0 CK0U | Af CK0U |
|---|---|---|---|---|
| MC | 0,495 | 0,329 | 0,355 | 0,329 |
| Soft Soil | 0,361 | 0,706 | 0,295 | 1,045 |
| HS | 0,360 | 0,711 | 0,297 | 1,008 |
| HS small | 0,349 | 0,752 | 0,291 | 1,141 |
| MCC | 0,283 | 1,084 | 0,259 | 2,318 |

- O MC Undrained (A) superestima o Su da argila NA em 37 a 75 % (CIU) e em 20 a 37 % (CK0U).
- HS e Soft Soil, com o mesmo K0nc e o mesmo Eoed, dão praticamente o mesmo Su.
- O Soft Soil chega ao pico em εa ≈ 1,6 %. O HS e o HS small só chegam perto de 17 %, e o MCC ainda sobe em 20 %.

## 3. Argila PA: o achado novo
- **HS e Soft Soil com ψ = 0 viram MC na argila PA.** Com OCR 2, 4 e 8, a trajetória não alcança o cap. O mecanismo de cisalhamento com ψ = 0 não gera εv plástica. O resultado é Af = 0,329 e Su = M·p'0/2, igual ao MC e independente do OCR. Na CIU, o Su/p'0 fica em 0,495 para OCR 2, 4 e 8. No CK0U, o Su em kPa fica entre 45 e 54 kPa; o Su/σ'v0 só sobe porque o σ'v0 cai.
- **O HS small fica no meio do caminho:** Af ≈ 0,46 constante de OCR 2 a 8 e Su/p'0 = 0,439. A hipótese é a regra de dilatância do HS small, que é contrátil abaixo de φcv. Isso precisa ser conferido no manual e no Python.
- **Só o MCC reproduz a tendência de Henkel/Skempton:** Af = 1,08, 0,41, 0,16 e −0,10 para OCR 1, 2, 4 e 8 (CIU).
- **SHANSEP (CK0U):** MCC dá S = 0,255 e m = 0,84, perto de Ladd & Foott (0,22 e 0,8). HS e Soft Soil dão S ≈ 0,31 e m ≈ 0,35; HS small dá 0,29 e 0,31.
- Consequência para projeto: em crosta pré-adensada ou argila PA, HS e Soft Soil (ψ = 0) dão o mesmo Su do MC. Superestimam com OCR ≈ 2 e subestimam muito com OCR ≥ 4 (0,50 × 1,42 no OCR 8 CIU, contra o MCC).

## 4. Como o SoilTest aplica o OCR
O script converte OCR em σ'p = OCR·σ'v0 (pressão de pré-adensamento vertical). No MCC, o Su obtido corresponde a p'c ≈ 0,94·σ'p (retroanálise com OCR 4 e 8). Portanto, o ensaio "isotrópico com OCR" do SoilTest não é um OCR isotrópico puro. Isso explica a diferença de 5 a 7 % entre SoilTest e Python no MCC PA do estudo do B.

## 5. Efeito do B no SoilTest
- **SoilTest × Python:** MC até 0,26 % em Su e 0,2 % em Δu; MCC NA até 0,3 %; MCC PA de 5 a 7 % (convenção do p'c, item 4).
- **B = 0,90 contra B = 1,00:**
  - Su: MC +3,3 %; MCC +1,7 % (OCR 1), +0,8 % (OCR 2), +0,6 % (OCR 4), +0,2 % (OCR 8).
  - Δu: MC −6,7 %; MCC OCR 8 com |Δu| −23 %.
- **O PLAXIS limita o νu a 0,499:** B = 1,00 vira B = 0,999. Com ν' = 0,25, o B máximo efetivo é ≈ 0,997. O νu padrão de 0,495 corresponde a B = 0,983 (lido no material).
