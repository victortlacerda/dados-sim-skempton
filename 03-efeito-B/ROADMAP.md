# Roadmap — Efeito do B de Skempton < 1 no triaxial CU

Série "Parâmetros de Skempton", item 3. Pasta: `C:\Users\User\artigos-dados\dados-sim-skempton\03-efeito-B`.
Atualizado em 05/12/2026, depois da campanha no PLAXIS SoilTest (04/12, 23h41).

## Onde estamos
- [x] Solver em Python (`sim_b.py`) com a formulação do Undrained A (Kw/n = B/(1−B)·K'0), MC e Modified Cam-Clay; testes contra soluções fechadas.
- [x] Primeira rodada em Python (B = 0,90 a 1,00; OCR 1 a 8).
- [x] **Automação do SoilTest** pela campanha por planilha do `plaxis3d-automacao` (pasta `plaxis3d/`, `RODAR_B_SOILTEST.bat`).
- [x] **Conferência no PLAXIS 3D SoilTest (26 ensaios).** Resultados em `resultados.md`, figuras 4 e 5:
  - o SoilTest usa o B do material; Kw/n = B/(1−B)·K'0 confirmado no Input;
  - B máximo = 0,9967 (ν_u ≤ 0,499); o padrão ν_u = 0,495 é B = 0,983;
  - MCC: p'c = 0,910·σ'p no SoilTest;
  - Python × PLAXIS: Su ≤ 0,3 % (MC, OCR 1–4), ≤ 0,65 % (OCR 8); curvas dentro de 0,5 kPa, exceto OCR 8 pós-pico.
- [x] **Achado que muda o artigo:** na formulação do PLAXIS o B entre 0,90 e 1 muda o Su ≤ 3,3 % e o Δu no estado crítico ≤ 1 % (Cam-Clay).
  O efeito grande de Δu "no pico" dos pré-adensados é deslocamento do pico, não perda de poropressão.

## Pergunta do artigo (revisada em 05/12)
> **A verificação do B (B ≥ 0,95) protege o quê?** Pela formulação do PLAXIS (fluido com rigidez constante ligada ao K' elástico), quase nada
> muda no Su e no Δu final. O efeito de um corpo de prova mal saturado vem do fluido ar-água, cuja rigidez cresce com Δu e com a contrapressão,
> e que o PLAXIS não representa. O artigo compara as duas coisas e diz quando o critério importa.

---

## Fase 1 — Fechar as pendências da conferência (1 a 2 dias)
1. [ ] **Regra do p'c no SoilTest (0,910·σ'p).** Descobrir de onde vem: testar outros M, ν' e σ'3 numa mini-campanha (6 ensaios) e ver se o fator
   muda. Hipóteses: K0nc interno do MCC, ou p'c calculado no estado (σ'p, K0nc·σ'p) com K0nc fixo. Documentar para todos os estudos de MCC da série.
2. [ ] **OCR 8 pós-pico** (Python 1,5 % abaixo em q, ~5 kPa em Δu, só com B = 0,90): conferir se o PLAXIS atualiza Kw/n ou e durante o ensaio;
   testar no `sim_b.py` Kw/n recalculado a cada passo.
3. [ ] **Métricas definitivas:** Su no q máx. e na (q/p')máx.; Δu em ε1 = 2, 5 e 15 %; deformação do pico. Atualizar `comparar_b.py`.
4. [ ] Padronizar a argila de referência com a série (o `02-A-modelos` usa φ' = 25°, λ* = 0,10, κ* = 0,02).

**Entrega:** tabela final PLAXIS × Python e a nota "como o SoilTest trata OCR e B" (serve a todos os estudos de CU da série).

## Fase 2 — Ampliar a campanha no SoilTest (1 dia de montagem + lote)
A campanha por planilha já roda sozinha; é só acrescentar linhas em `materiais_B.csv` e `campanha_B.csv`.
1. [ ] **HS, HSsmall, Soft Soil e SSC** com B = 0,90 / 0,95 / 0,98 / máx. (o Kw/n do HS vem de Eur e ν_ur: conferir no `materiais_lidos.csv`).
2. [ ] **CK0U** (consolidação K0 da campanha) e **extensão** (TE).
3. [ ] **Faixa larga de B** (0,50; 0,70; 0,80) para mostrar onde o efeito passa a importar na formulação do PLAXIS.
4. [ ] Argila rija (κ menor, E' maior no MC): o B é o mesmo, mas o K' muda — conferir que as razões não mudam.

**Entrega:** mapa Su(B)/Su(máx.) e Δu(B)/Δu(máx.) por modelo × OCR × trajetória, todo do PLAXIS.

## Fase 3 — Variante "laboratório": fluido ar-água (contribuição principal) (4 a 6 dias)
O PLAXIS usa Kw/n constante. No corpo de prova real, o ar comprime e dissolve, e o B sobe com Δu e com a contrapressão.
1. [ ] Fluido: Cf = Sr·Cw + (1 − Sr)/u_abs (Boyle), u_abs = contrapressão + Δu + patm; opcional, dissolução por Henry com o tempo.
2. [ ] Kw/n função de Δu e Sr no `sim_b.py` (mesmo solver, validado pelo PLAXIS no caso de Kw/n constante).
3. [ ] Simular a **verificação do B** (incrementos de σ3 e de contrapressão) e o cisalhamento: B × contrapressão × Sr × rigidez do solo.
4. [ ] Comparar com o B constante (PLAXIS): para o mesmo B medido no início, quanto muda o Su e o Δu?
5. [ ] Solo rijo: B < 1 mesmo saturado (Black & Lee, 1973); conferir a redação do critério na ASTM D4767 e nas normas usadas no Brasil.

**Entrega:** ábacos B × contrapressão × Sr × rigidez e o efeito real no Su e no Δu.

## Fase 4 — Banco sintético e correção prática (3 a 4 dias)
1. [ ] Hipercubo latino (M, λ, κ, ν', OCR, p'0, B ou Sr + contrapressão, trajetória); milhares de casos em Python, subconjunto no SoilTest.
2. [ ] Correção do A no laboratório: A = Δu/(B·Δq) no trecho elástico (confirmado no PLAXIS: A aparente do MC = 0,300 = 0,90/3).
3. [ ] CSV/Parquet + README dos campos, como nos outros dados-sim.

## Fase 5 — Artigo (5 a 8 dias)
**Título provisório:** "O parâmetro B de Skempton no ensaio CU: o que o critério B ≥ 0,95 protege — simulações no PLAXIS e com fluido ar-água".

Estrutura: introdução (verificação do B) → formulação (Undrained A, Kw/n, ν_u ≤ 0,499; fluido ar-água) → validação (Python × SoilTest)
→ efeito do B no PLAXIS (Su, Δu, A, deslocamento do pico) → variante de laboratório → recomendações → conclusões.

Figuras: (1) Su/Δu × B; (2) trajetórias MIT (Lambe) e Cambridge; (3) Δu × ε1; (4) PLAXIS × Python; (5) efeito do B no PLAXIS;
(6) ábaco B × contrapressão × Sr; (7) mapa de viés por OCR e rigidez.

Recados práticos já garantidos: o ν_u padrão do PLAXIS é B = 0,983; B = 1 não é atingível (máx. 0,9967 com ν' = 0,25);
o "OCR" do SoilTest no MCC não é o OCR isotrópico (p'c = 0,910·σ'p).

Revistas possíveis: Geotechnical Testing Journal, Soils and Rocks, COBRAMSEG.

## Ligação com a série
- Os achados de B máx., ν_u padrão e p'c = 0,910·σ'p valem para todos os estudos de CU com MCC no SoilTest
  (`02-A-modelos`, dados-sim-triaxial, Af × OCR, trajetórias de tensões).
- Item 5 da série (Undrained A × B × C): o B só existe no Undrained A.

## Ordem sugerida
1. Fase 1, itens 1 e 3 (mini-campanha do p'c + métricas).
2. Fase 2 (HS/SSC e CK0U) num único lote do SoilTest.
3. Fase 3, que é o que torna o artigo novo.
