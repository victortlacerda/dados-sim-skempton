# Roadmap — dados-sim-skempton

## Etapas (visão geral)

| # | etapa | situação | onde está |
|---|---|---|---|
| 1 | Artigo 1 — CU NA com 5 modelos em Python | ✅ | `02-A-modelos/` |
| 2 | Artigo 1 — campanha SoilTest (CIU e CK0U, OCR 1–8, 34 ensaios) | ✅ | `03-plaxis-soiltest/`, `RESULTADOS-SOILTEST.md` |
| 3 | Artigo 1 — conferir a dilatância do HS small no manual (Li & Dafalias) | ✅ (feito no dados-sim-af-ocr) | dados-sim-af-ocr/ANALISE_PLAXIS.md |
| 4 | Artigo 2 — efeito do B em Python (MC e MCC, OCR 1–8) | ✅ | `03-efeito-B/sim_b.py`, `resultados.md` |
| 5 | Artigo 2 — conferência no SoilTest (26 ensaios) | ✅ | `03-efeito-B/plaxis3d/` |
| 6 | Artigo 2 — variante com Kw/n dependente de Δu (bolhas, Boyle/Henry) | ⬜ | ROADMAP detalhado |
| 7 | Rascunhos dos dois artigos | ⏳ | README |

## Próximos passos para fechar o artigo

- [ ] Decidir se o Artigo 2 (efeito do B) vira repositório próprio ou continua aqui.
- [ ] Artigo 1: decidir CK0U do MCC com K0nc do próprio modelo (0,754) ou mostrar a inconsistência com Jaky como limitação.
- [ ] Artigo 2: rodar a variante com fluido de rigidez variável e uma comparação com dados de laboratório (B medido × Δu).
- [ ] Escrever os textos e cortar cada artigo para 8 páginas.

Legenda: ✅ feito · ⚠️ feito com pendência · ⏳ em andamento · ⬜ não iniciado

---

## Roadmap detalhado (histórico do projeto)


Série "Parâmetros de Skempton" no ensaio triaxial CU: o que os modelos constitutivos do PLAXIS fazem com o A e o B, e quanto isso muda o Su de projeto.

Atualizado em 05/12/2026, depois das campanhas no SoilTest. Os resultados estão em `RESULTADOS-SOILTEST.md`.

---

## Onde estamos

| Frente | Situação | Onde está |
|---|---|---|
| A nos modelos, Python (CIU NA) | Feito | `02-A-modelos/` |
| A nos modelos, SoilTest (MC, HS, HS small, SS, MCC; CIU e CK0U; OCR 1–8) | **Feito: 44 curvas** | `03-plaxis-soiltest/soiltest_saida/campanha_20261204_234407` |
| B < 1, Python | Feito | `03-efeito-B/` |
| B < 1, SoilTest (MC; MCC OCR 1–8) | **Feito: 26 curvas** | `03-efeito-B/plaxis3d/soiltest_saida/campanha_20261204_234105` |
| SSC no SoilTest, extensão, B manual em HS/SS | Falta | — |
| Python com OCR, K0 e Soft Soil | Falta | — |
| Dados reais publicados | Não iniciado | — |
| Problema de contorno (aterro) | Não iniciado | — |
| Repositório GitHub | Não criado | — |

**O que a conferência no SoilTest mostrou**
1. O Python está validado no NA: MC e MCC até 1 % de diferença, HS small 1 %, HS 4 % (cap).
2. A ≠ 1/3 na argila NA está confirmado: o MC superestima o Su em 37 a 75 % (CIU).
3. **Achado novo:** na argila PA, HS e Soft Soil com ψ = 0 viram MC (Af = B/3, Su independente do OCR). O HS small fica com Af ≈ 0,46 constante. Só o MCC segue Henkel/Skempton e a SHANSEP (m = 0,84; HS/SS dão m ≈ 0,35).
4. No SoilTest, o OCR vira σ'p vertical. No MCC isso dá p'c ≈ 0,94·σ'p, e é a causa dos 5 a 7 % de diferença no MCC PA do estudo do B.
5. Sobre o B: o νu padrão equivale a B ≈ 0,983–0,987 e dá Af do MC = 0,329. O PLAXIS não chega a B = 1 (νu máximo de 0,499, B ≈ 0,997).

**Mudança de rumo:** o artigo deixa de ser só "o MC superestima o Su da argila NA" e passa a ter duas metades:
- NA: o A = 1/3 do MC.
- PA: o A = 1/3 que reaparece no HS e no Soft Soil quando ψ = 0.

---

## Fase 0 — Organização (½ dia)
- [x] Pasta `dados-sim-skempton`, pastas antigas na Lixeira, um `.bat` por campanha.
- [ ] Repositório `victortlacerda/dados-sim-skempton` (scripts, planilhas, CSVs das campanhas; sem os HTML pesados).
- [ ] Uma argila de referência única: B e A ainda usam parâmetros diferentes (B: λ = 0,20, κ = 0,04, ν' = 0,25; A: λ* = 0,10, κ* = 0,02, νur = 0,20).
- [ ] Mover `03-efeito-B/ROADMAP.md` para dentro deste roadmap (hoje são dois).

## Fase 1 — Fechar a conferência SoilTest × Python (2–3 dias) ← próximo passo
- [ ] **Convenção do OCR:** levar para o Python o p'c que o SoilTest usa (σ'p vertical → p'c pela elipse com o K0 do PLAXIS). Meta: MCC PA abaixo de 1 % (hoje 5 a 7 %).
- [ ] **HS (4 %):** ler o α e o β que o PLAXIS calculou (echo do material) e usar no Python.
- [ ] **HS small:** implementar no Python a regra de dilatância do HS small (conferir no manual, Material Models) e ver se reproduz Af ≈ 0,46 na PA e 0,75 na NA.
- [ ] **Soft Soil e PA/CK0U no `cu_modelos.py`**, para cobrir toda a matriz do SoilTest.
- [ ] Tabela final de erros SoilTest × Python (apêndice do artigo).

## Fase 2 — Campanhas que faltam no SoilTest (2–3 dias)
- [ ] **B manual no HS, HS small e SS:** dá para fazer só pela planilha de materiais (`UndrainedNuDefinitionMethod` e `SkemptonB`, que já funcionaram no MC e no MCC), sem mexer no código.
- [ ] **ψ > 0 e corte de dilatância no HS/SS PA:** ver se algum ajuste de parâmetro recupera o Af(OCR). Se nenhum recuperar, isso é uma recomendação para o artigo.
- [ ] **Extensão (CIUE/CK0UE):** o SoilTest tem `Direction = Extension`. Entra como opção nova no script validado, marcada "[não testado]" até rodar.
- [ ] **SSC:** o script validado não mapeia o modelo 6. Entra como módulo em desenvolvimento, sem mexer no que foi validado. Inclui velocidade de 0,01 a 100 %/h e τ.
- [ ] **OCR fino:** 1,2 e 1,5. É onde o cap do HS/SS deixa de ser alcançado, e vale achar o OCR de transição.

## Fase 3 — Dados reais publicados (3–5 dias, pode começar já)
- [ ] CIU/CK0U de argilas moles brasileiras (Sarapuí/RJ, Santos/SP, Juturnaíba, Recife, Florianópolis): Af, Su/σ'v0, OCR, λ*, κ*, φ', IP; pasta `dados_publicados/` com a fonte por linha.
- [ ] Séries clássicas NA × PA (Weald e London clay; Henkel, Bishop & Henkel; Boston Blue Clay e SHANSEP).
- [ ] Ver em que faixa os dados reais de Af × OCR caem: entre o MCC e o HS/SS?

## Fase 4 — Problema de contorno: aterro sobre argila mole com crosta (4–6 dias)
- [ ] PLAXIS 2D (automação `plaxis2d-automacao`): aterro sobre argila NA com crosta PA (OCR 3 a 8 no topo).
- [ ] Modelos: MC Undrained A, MC Undrained B (Su do MCC ou dos dados), SS, HS, HS small, MCC.
- [ ] Saídas: FS, altura crítica, Δu no eixo, recalques. A crosta é onde HS/SS = MC deve pesar.
- [ ] Ligação com LEM × FEM: o mesmo aterro no Slide com Su constante e crescente.

## Fase 5 — Banco sintético (2–3 dias)
- [ ] Monte Carlo (φ', λ*, κ*, OCR, K0, B) no Python já validado. Rodar uma amostra de ~100 casos no SoilTest para provar que o Python reproduz.
- [ ] Fator de correção Su(modelo)/Su(MCC) por OCR e Λ = 1 − κ*/λ*; mapa de quando cada modelo serve.

## Fase 6 — Artigo (5–7 dias)
Proposta: **"A ≠ 1/3 nos modelos do PLAXIS: Mohr-Coulomb, Hardening Soil, Soft Soil e Cam-Clay no triaxial CU de argilas NA e PA"**.
1. Introdução: Undrained (A) e o A de Skempton.
2. Teoria: Δp' = 0 no elástico perfeitamente plástico; endurecimento volumétrico (cap, MCC); ψ = 0 e o mecanismo de cisalhamento; o B por trás do νu.
3. Método: Python + SoilTest (tabela de validação), argila de referência, matriz.
4. NA: Su e Af por modelo; CIU × CK0U.
5. PA: Af × OCR, Su × OCR, SHANSEP; HS/SS = MC com ψ = 0; HS small.
6. B: νu padrão, A aparente = B·A, limite de B no PLAXIS.
7. Dados reais.
8. Aterro com crosta.
9. Recomendações: quando usar Undrained (A), (B) ou (C); que modelo e que ψ usar na PA.

Destino: Soils and Rocks ou Geotecnia (SPG). O B pode virar nota técnica separada (COBRAMSEG).

## Fase 7 — Divulgação (1 dia)
- [ ] LinkedIn com PDF; app interativo "Af × OCR por modelo".

---

## Ordem sugerida
| # | Fase | Esforço | Depende de |
|---|---|---|---|
| 1 | Fechar SoilTest × Python | 2–3 dias | — |
| 2 | Campanhas que faltam (B manual, ψ, extensão, SSC, OCR fino) | 2–3 dias | — (corre junto com a 1) |
| 3 | Dados reais | 3–5 dias | — (pode começar já) |
| 4 | Aterro | 4–6 dias | 1, 2, 3 |
| 5 | Banco sintético | 2–3 dias | 1 |
| 6 | Artigo | 5–7 dias | 1–5 |

## Decisões em aberto
- **Um artigo ou dois?** (NA + PA juntos, ou a PA vira um artigo próprio: "HS e Soft Soil com ψ = 0 não enxergam o OCR no Su").
- Argila de referência única.
- Critério de ruptura oficial: q máx. em 20 % é o que se usa hoje; o MCC ainda sobe em 20 %.
- Revista.

## Riscos
- A explicação do HS small (dilatância contrátil) é hipótese até conferir no manual e no Python.
- A convenção do OCR no SoilTest precisa estar explicada no artigo, senão o revisor compara com OCR isotrópico puro.


---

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

