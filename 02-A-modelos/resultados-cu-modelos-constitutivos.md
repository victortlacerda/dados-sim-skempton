# Resultados: CIU num ponto em argila NA — MC × HS × HSsmall × SSC × MCC (04/12/2026)

Script: cu_modelos.py + figs.py (implementação própria em Python, elemento único; não é saída do PLAXIS).

## Montagem
- CIU, NA (OCR = 1), p'0 = 50, 100, 200 kPa; εa até 20%; εv = 0 (Undrained A). A = Δu/Δq (Δσ3 = 0).
- Argila: φ' = 25°, c' = 0, ψ = 0 → M = 0,984; λ* = 0,10; κ* = 0,02; μ* = 0,004; νur = 0,20 em todos.
- HS (m = 1, pref = 100): Eoed = 1000, E50 = 2000, Eur = 9000 kPa, Rf = 0,9; cap calibrado por K0nc = 0,577 e Eoed → α = 0,857, β = 0,075; ψm = 0.
- HSsmall: G0ref = 12 MPa, γ0,7 = 2×10⁻⁴. SSC: τ = 1 dia, M da elipse = 3,0 − 2,8·K0nc = 1,38, ruptura MC; padrão 1%/h. MCC: M = 0,984.
- Verificação: MCC bate com a solução fechada (Su/p'0 = (M/2)·0,5^Λ = 0,283; Af = 1,087).

## Resultados (normalizados; iguais para os três p'0)
| Modelo | Su/p'0 | Af | p'f/p'0 | εa na ruptura |
|---|---|---|---|---|
| MC | 0,492 | 0,333 | 1,00 | 3,9% |
| MCC | 0,283 | 1,087 | 0,574 | (assíntota, 20%) |
| HS | 0,345 | 0,697 | 0,749 | (ainda subindo em 20%) |
| HSsmall | 0,345 | 0,697 | 0,749 | (idem) |
| SSC 1%/h | 0,404 | 0,555 | 0,821 | 1,25% (pico, depois amolece pela linha MC) |

- MC superestima Su em 74% sobre o MCC e 43% sobre o HS: Δp' = 0 até tocar a linha MC, então Su = M·p'0/2 independe de E e ν.
- HSsmall = HS na ruptura: a rigidez de pequenas deformações só muda q para εa < ~0,1% (≈ 25% maior em 0,01%), porque na argila NA as duas superfícies (cisalhamento e cap) escoam desde q = 0.
- O excesso de poropressão do HS vem do cap (com ψm = 0, o mecanismo de cisalhamento não gera εv plástica).
- SSC × velocidade (p'0 = 100): Su/p'0 = 0,336 / 0,368 / 0,404 / 0,443 / 0,481 para 0,01 / 0,1 / 1 / 10 / 100 %/h (≈ +9–10% por ciclo log); Af = 0,81 → 0,36. Em velocidade muito alta o SSC volta a A ≈ 1/3 e Su ≈ MC.

## Pendências
Ver ROADMAP.md na raiz da pasta.
