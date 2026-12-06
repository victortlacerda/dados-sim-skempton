# dados-sim-skempton — parâmetros de Skempton A e B no triaxial CU com modelos do PLAXIS

> Série **artigos-dados** · pasta local `C:\Users\User\artigos-dados\dados-sim-skempton` · situação em 06/12/2026: **Python e PLAXIS 3D SoilTest concluídos para os dois estudos; artigo a escrever (duas frentes na mesma pasta)**

## Tema

Série "Parâmetros de Skempton" no ensaio triaxial CU, com duas frentes que hoje estão **na mesma pasta**:

- **Artigo 1 — "A ≠ 1/3: o que o Mohr-Coulomb não consegue representar"** (`02-A-modelos/` e `03-plaxis-soiltest/`):
  com comportamento elástico perfeitamente plástico isotrópico, o MC em Undrained A gera A = 1/3 até a ruptura e
  superestima o su da argila NA. Compara MC, HS, HS small, Soft Soil/SSC e Modified Cam-Clay (Af, su, trajetórias;
  CIU e CK0U; OCR 1, 2, 4 e 8).
- **Artigo 2 — "Efeito do B < 1"** (`01-B/` e `03-efeito-B/`): quanto um corpo de prova mal saturado (B de 0,90 a 1,00)
  distorce Δu e su, na formulação do Undrained A do PLAXIS.

## Objetivos

- Artigo 1: quantificar o erro do MC no su e no Af da argila NA e mostrar como cada modelo trata a argila pré-adensada.
- Artigo 1: comparar o SHANSEP (S e m) dos modelos com Ladd & Foott (1974).
- Artigo 2: medir Δu e su para B entre 0,90 e 1,00 (MC e MCC, OCR 1 a 8) e propor a correção prática A = Δu/(B·Δq).
- Conferir as duas frentes no PLAXIS 3D SoilTest e documentar como o SoilTest trata B, νu e OCR.

## Procedimento

1. Modelos em ponto material em Python: MC, HS, HS small, SSC e MCC (`02-A-modelos/cu_modelos.py`), argila φ' = 25°, λ* = 0,10, κ* = 0,02.
2. CIU NA com p'0 = 50, 100 e 200 kPa até εa = 20 % (`figs.py`); SSC em cinco velocidades.
3. Efeito do B: fluido com rigidez Kw/n = B/(1 − B)·K' (formulação do Undrained A), B de 0,90 a 1,00, MC e MCC com OCR 1, 2, 4, 8 (`03-efeito-B/sim_b.py`).
4. Campanhas no PLAXIS 3D SoilTest pela automação do plaxis3d-automacao: 34 ensaios/44 curvas para o A por modelo e 26 ensaios para o B.
5. Comparação SoilTest × Python e análise (`03-plaxis-soiltest/analisar_skempton.py`, `03-efeito-B/plaxis3d/comparar_b.py`).

## Principais resultados até agora

- Argila NA (SoilTest, CIU): su/p'0 = 0,495 (MC), 0,361 (SS), 0,360 (HS), 0,349 (HS small), 0,283 (MCC); Af = 0,33 / 0,71 / 0,71 / 0,75 / 1,08. O MC superestima su em 37 % a 75 %.
- Argila PA: HS e SS com ψ = 0 viram MC (Af = 0,329, su/p'0 = 0,495 em qualquer OCR); só o MCC segue Henkel (Af = 1,08 → −0,10 de OCR 1 a 8).
- SHANSEP (CK0U): MCC S = 0,255 e m = 0,84 (Ladd & Foott: 0,22 e 0,8); HS e SS S ≈ 0,31 e m ≈ 0,35.
- Efeito do B: de 1,00 para 0,90, su sobe ≤ 3,4 % (MC) e ≤ 1,7 % (MCC NA), mas Δu cai 6,7 % no MC e |Δu| cai até 44 % na PA dilatante.
- O PLAXIS limita νu a 0,499 (B máximo 0,9967 com ν' = 0,25); o padrão νu = 0,495 equivale a B ≈ 0,983–0,987.

## Organização do repositório

| caminho | conteúdo |
|---|---|
| `README.md` | introdução e rascunhos dos dois artigos |
| `ROADMAP.md, DECISOES.md` | etapas e decisões das duas frentes |
| `01-B/` | primeiro resumo do estudo do B (MC e MCC) |
| `02-A-modelos/` | CU com 5 modelos em Python (Artigo 1) |
| `03-efeito-B/` | efeito do B < 1 em Python e no SoilTest (Artigo 2) |
| `03-plaxis-soiltest/` | campanha do A por modelo no SoilTest e análise (Artigo 1) |
| `RESULTADOS-SOILTEST.md` | resultados das duas campanhas no SoilTest |
| `figuras/` | figuras numeradas dos dois artigos (A = Artigo 1, B = Artigo 2) |
| `referencias/, docs/` | referências ABNT; manual anterior e regras COBRAMSEG |

## Relação com outros repositórios

- **Duas frentes de artigo na mesma pasta** (A por modelo e efeito do B). Sugestão: manter assim no GitHub, com dois rascunhos neste README, ou separar o Artigo 2 num repositório próprio (ex.: `dados-sim-skempton-b`) quando for submeter.
- **dados-sim-triaxial** também compara 5 modelos no CU (sobreposição com `02-A-modelos/`).
- **dados-sim-af-ocr** e **dados-sim-trajetorias-tensoes** medem Af × OCR no SoilTest; o resultado de `03-plaxis-soiltest` (HS = MC na argila PA; HS small Af ≈ 0,46) é o mesmo achado com outra argila.
- O B = 0,987 do Undrained A explica o Af = 0,329 do MC em todos os outros estudos.

---

# Rascunho do artigo 1 (A ≠ 1/3) — formato COBRAMSEG 2026

> Regras em [`docs/COBRAMSEG2026.md`](docs/COBRAMSEG2026.md): **4 a 8 páginas**, template oficial, sem divulgação comercial, resumo + abstract, referências ABNT. Texto entre **[colchetes]** indica o que falta escrever; o restante já é texto de rascunho a partir dos resultados do repositório.

**Tema do congresso sugerido:** Propriedades e comportamento de solos / modelagem numérica

**Título:** A ≠ 1/3: o parâmetro A de Skempton e a resistência não drenada de argilas em cinco modelos constitutivos

**Title:** A ≠ 1/3: Skempton's A parameter and the undrained strength of clays in five constitutive models

**Autores:** [AUTORES — nome completo, filiação (instituição/empresa), cidade, e-mail; coautores, se houver]

## RESUMO

[RESUMO — um parágrafo com contexto, objetivo, método, principais números e conclusão; mesmo conteúdo do abstract; conferir o limite de palavras no template (sugestão: até 200 palavras)]

[Rascunho] Em análises não drenadas em tensões efetivas, o Mohr-Coulomb gera A = 1/3 até a ruptura e, por isso,
superestima a resistência de argilas normalmente adensadas. Este trabalho compara o Mohr-Coulomb com o Hardening
Soil, o HS small, o Soft Soil e o Cam-Clay Modificado em ensaios triaxiais CIU e CK0U simulados no PLAXIS SoilTest,
com OCR de 1 a 8. Na argila normalmente adensada, o Mohr-Coulomb superestima o su em 37 % a 75 % (CIU). Na argila
pré-adensada, o HS e o Soft Soil com dilatância nula passam a se comportar como o Mohr-Coulomb (Af = 0,33 e su
independente do OCR), e só o Cam-Clay Modificado reproduz a tendência de Henkel e o SHANSEP de Ladd & Foott
(S = 0,255; m = 0,84). [completar com a recomendação prática]

**PALAVRAS-CHAVE:** Parâmetros de Skempton; resistência não drenada; Mohr-Coulomb; Hardening Soil; Cam-Clay.

## ABSTRACT

[ABSTRACT — tradução fiel do resumo para o inglês, depois que o resumo estiver fechado]

**KEYWORDS:** Skempton parameters; undrained strength; Mohr-Coulomb; Hardening Soil; Cam-Clay.

## 1 INTRODUÇÃO

[INTRODUÇÃO — o que colocar: Undrained A no projeto; por que o MC dá A = 1/3; objetivo; 0,6 página]

## 2 FUNDAMENTAÇÃO TEÓRICA

[FUNDAMENTAÇÃO — o que colocar: A e B de Skempton; trajetória vertical do MC; como cap, dilatância e estado crítico geram Δu; SHANSEP; 1 página]

## 3 METODOLOGIA

[METODOLOGIA — o que colocar: argila e parâmetros (Tabela 1), Python × SoilTest, CIU e CK0U, OCR 1–8, conversão do OCR no SoilTest; 1,2 página]

## 4 RESULTADOS E DISCUSSÃO

[RESULTADOS — o que colocar: NA: Tabela 2 e Fig. A1/A2; PA: trajetórias (A3, A4) e Af/su × OCR (A5); SHANSEP; 3,3 páginas]

| modelo | su/p'0 CIU | Af CIU | su/σ'v0 CK0U | Af CK0U |
|---|---|---|---|---|
| MC | 0,495 | 0,329 | 0,355 | 0,329 |
| Soft Soil | 0,361 | 0,706 | 0,295 | 1,045 |
| HS | 0,360 | 0,711 | 0,297 | 1,008 |
| HS small | 0,349 | 0,752 | 0,291 | 1,141 |
| MCC | 0,283 | 1,084 | 0,259 | 2,318 |

**Tabela 2.** Argila NA no PLAXIS SoilTest (o Af = 2,32 do MCC no CK0U vem do K0 de Jaky diferente do K0nc do MCC: discutir).

![Fig. A1](figuras/FigA1_cu_5modelos_python.png)

![Fig. A5](figuras/FigA5_Af_su_x_OCR.png)

[completar: na PA, HS/SS com ψ = 0 = MC; HS small Af ≈ 0,46; MCC Af = 1,08; 0,41; 0,16; −0,10 (OCR 1, 2, 4, 8)]

## 5 CONCLUSÕES

[CONCLUSÕES — o que colocar: 3 a 4 conclusões com números e a recomendação de uso; 0,4 página]

## AGRADECIMENTOS

[AGRADECIMENTOS — opcional; instituições, licenças de software, quem cedeu dados]

## REFERÊNCIAS BIBLIOGRÁFICAS

[REFERÊNCIAS — ABNT NBR 6023, ordem alfabética; só o que for citado no texto. Lista de trabalho em [`referencias/REFERENCIAS.md`](referencias/REFERENCIAS.md)]

## Orçamento de páginas (meta: 8 páginas no template)

| parte | páginas | figuras/tabelas |
|---|---|---|
| Título, resumo, abstract | 0,6 | — |
| 1 Introdução | 0,6 | — |
| 2 Fundamentação | 1,0 | — |
| 3 Metodologia | 1,2 | Tabela 1 |
| 4 Resultados | 3,3 | Figs. A1–A5, Tabela 2 |
| 5 Conclusões | 0,4 | — |
| Referências | 0,9 | — |

# Rascunho do artigo 2 (efeito do B < 1) — formato COBRAMSEG 2026

> Regras em [`docs/COBRAMSEG2026.md`](docs/COBRAMSEG2026.md): **4 a 8 páginas**, template oficial, sem divulgação comercial, resumo + abstract, referências ABNT. Texto entre **[colchetes]** indica o que falta escrever; o restante já é texto de rascunho a partir dos resultados do repositório.

**Tema do congresso sugerido:** Ensaios de laboratório / propriedades e comportamento de solos

**Título:** Efeito do parâmetro B de Skempton menor que 1 na poropressão e na resistência não drenada de ensaios triaxiais CU

**Title:** Effect of Skempton's B parameter below unity on pore pressure and undrained strength in CU triaxial tests

**Autores:** [AUTORES — nome completo, filiação (instituição/empresa), cidade, e-mail; coautores, se houver]

## RESUMO

[RESUMO — um parágrafo com contexto, objetivo, método, principais números e conclusão; mesmo conteúdo do abstract; conferir o limite de palavras no template (sugestão: até 200 palavras)]

[Rascunho] A verificação do parâmetro B antes do adensamento é obrigatória em ensaios triaxiais CU, mas o efeito
de um B entre 0,90 e 1,00 sobre os resultados raramente é quantificado. Com a formulação não drenada do PLAXIS,
na qual a rigidez do fluido é atrelada ao B (Kw/n = B/(1 − B)·K'), foram simulados ensaios CIU no Mohr-Coulomb e no
Cam-Clay Modificado com OCR de 1 a 8, em Python e no PLAXIS SoilTest. Reduzir B de 1,00 para 0,90 altera o su em no
máximo 3,4 %, mas reduz a poropressão em 6,7 % no trecho elástico e o excesso negativo da argila fortemente
pré-adensada em até 44 %. A correção A = Δu/(B·Δq) recupera o A no trecho elástico. [completar]

**PALAVRAS-CHAVE:** Parâmetro B; saturação; ensaio triaxial; poropressão; PLAXIS.

## ABSTRACT

[ABSTRACT — tradução fiel do resumo para o inglês, depois que o resumo estiver fechado]

**KEYWORDS:** B parameter; saturation; triaxial test; pore pressure; PLAXIS.

## 1 INTRODUÇÃO

[INTRODUÇÃO — o que colocar: saturação por contrapressão e critério de B (≥ 0,95 nas normas); pergunta: quanto um B < 1 muda Δu e su? 0,6 página]

## 2 FUNDAMENTAÇÃO TEÓRICA

[FUNDAMENTAÇÃO — o que colocar: B = 1/(1 + nKw⁻¹K'); relação B ↔ νu do PLAXIS: B = 3(νu − ν')/[(1 + νu)(1 − 2ν')]; Black & Lee (1973) para solos rijos; 0,8 página]

## 3 METODOLOGIA

[METODOLOGIA — o que colocar: MC e MCC, OCR 1–8, B 0,90 a 1,00, p'0 = 100 kPa; Python e SoilTest; limite νu = 0,499; 1 página]

## 4 RESULTADOS E DISCUSSÃO

[RESULTADOS — o que colocar: Figs. B1–B5 e tabela B = 0,90/1,00; por que su quase não muda; Δu na PA dilatante; correção prática; 3,5 páginas]

| caso | su(B=1) | su(0,90)/su(1) | Δu_f(0,90)/Δu_f(1) | A aparente |
|---|---|---|---|---|
| MC (ψ = 0) | 50,0 kPa | 1,034 | 0,93 | 0,333 → 0,300 |
| MCC OCR 1 | 28,7 kPa | 1,014 | 0,99 | 1,07 → 1,05 |
| MCC OCR 2 | 50,0 kPa | 1,007 | 0,98 | 0,33 → 0,33 |
| MCC OCR 4 | 89,3 kPa | 1,005 | 1,24 | 0,12 → 0,15 |
| MCC OCR 8 | 155,5 kPa | 0,994 | 0,56 | −0,12 → −0,07 |

**Tabela 2.** B = 0,90 em relação a B = 1,00 (Python; SoilTest confirma dentro de 0,3 % no MC e no MCC NA).

![Fig. B1](figuras/FigB1_su_du_x_B.png)

![Fig. B5](figuras/FigB5_efeito_B_plaxis.png)

[completar a discussão e a limitação: B constante no PLAXIS × fluido que enrijece com Δu num corpo de prova real]

## 5 CONCLUSÕES

[CONCLUSÕES — o que colocar: 3 conclusões com números e a recomendação para o laboratório; 0,4 página]

## AGRADECIMENTOS

[AGRADECIMENTOS — opcional; instituições, licenças de software, quem cedeu dados]

## REFERÊNCIAS BIBLIOGRÁFICAS

[REFERÊNCIAS — ABNT NBR 6023, ordem alfabética; só o que for citado no texto. Lista de trabalho em [`referencias/REFERENCIAS.md`](referencias/REFERENCIAS.md)]

## Orçamento de páginas (meta: 8 páginas no template)

| parte | páginas | figuras/tabelas |
|---|---|---|
| Título, resumo, abstract | 0,6 | — |
| 1 Introdução | 0,6 | — |
| 2 Fundamentação | 0,8 | equações de B |
| 3 Metodologia | 1,0 | Tabela 1 |
| 4 Resultados | 3,5 | Figs. B1–B5, Tabela 2 |
| 5 Conclusões | 0,4 | — |
| Referências | 0,9 | — |

