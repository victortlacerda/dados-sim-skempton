# Registro de decisões — dados-sim-skempton

Cada entrada diz **o que** foi decidido, **por quê** e **onde** está no repositório.

### D01 — Mesma argila em todas as frentes (φ' = 25°, c' = 0,1 kPa no PLAXIS, ψ = 0, λ* = 0,10, κ* = 0,02, νur = 0,20)
- **Por quê:** comparação direta entre modelos e com o estudo do B
- **Onde:** `RESULTADOS-SOILTEST.md`

### D02 — q com sinal (σ'a − σ'r) na análise do SoilTest
- **Por quê:** o `q_kPa` do SoilTest vem sem sinal e distorcia o Af no CK0U com OCR 4 e 8
- **Onde:** `03-plaxis-soiltest/analisar_skempton.py`

### D03 — Efeito do B modelado como no PLAXIS: Kw/n = B/(1 − B)·K' (K' no início do cisalhamento)
- **Por quê:** reproduzir o que o usuário do PLAXIS faz; confirmado no SoilTest (Kw/n lido no Input)
- **Onde:** `03-efeito-B/sim_b.py`, `resultados.md`

### D04 — B = 1,00 tratado como 0,9967 (limite νu = 0,499)
- **Por quê:** o PLAXIS não aceita B = 1; entrar 1,00 ou 0,999 dá o mesmo ensaio
- **Onde:** `03-efeito-B/resultados.md`

### D05 — OCR do SoilTest documentado como σ'p vertical (p'c = 0,91·σ'p no MCC)
- **Por quê:** explica a diferença de 5–7 % no MCC PA entre SoilTest e Python
- **Onde:** `RESULTADOS-SOILTEST.md` item 4

### D06 — Automação do SoilTest copiada sem mudanças do plaxis3d-automacao (commit d1b299f) em cada subpasta
- **Por quê:** manter cada campanha reproduzível sozinha
- **Onde:** `03-plaxis-soiltest/plaxis_soiltest_auto.py`, `03-efeito-B/plaxis3d/`

### D07 — Saídas brutas por ensaio do SoilTest (CSV/HTML/gráficos de cada caso) ficam só no PC; no GitHub vão resumos, comparações e figuras
- **Por quê:** reduzir o repositório; regeneráveis pelo SoilTest
- **Onde:** `soiltest_saida/campanha_*/`

### D08 — Duas frentes de artigo mantidas na mesma pasta por enquanto
- **Por quê:** compartilham a argila, o código e as campanhas
- **Onde:** README (dois rascunhos)

### D09 — Estrutura padrão da série artigos-dados (README = introdução + rascunho do artigo; ROADMAP.md; DECISOES.md; docs/; figuras/; referencias/)
- **Por quê:** deixar todos os repositórios com a mesma cara e o artigo pronto para preencher no formato COBRAMSEG 2026
- **Onde:** raiz do repositório; regras em docs/COBRAMSEG2026.md

### D10 — O README técnico anterior foi preservado em docs/README_tecnico.md (links corrigidos)
- **Por quê:** o README da raiz passou a ser o texto do artigo; o manual de uso continua disponível
- **Onde:** docs/README_tecnico.md

### D11 — figuras/ guarda cópias numeradas na ordem do artigo; os scripts não foram alterados
- **Por quê:** organizar as imagens sem arriscar quebrar caminhos dos scripts já validados
- **Onde:** figuras/README.md (índice com legenda, origem e script) e organizar_figuras.py
