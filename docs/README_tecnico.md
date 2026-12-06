> Manual técnico original do repositório (antes era o README da raiz). O README da raiz agora traz a introdução e o rascunho do artigo.

# dados-sim-skempton

Parâmetros de Skempton (A e B) no ensaio triaxial CU simulado com modelos constitutivos do PLAXIS, implementados em Python (modelo de ponto).

## Pastas
- `01-B/` — efeito do B < 1 (MC e Modified Cam-Clay, OCR 1–8). Resumo em `resultados-skempton-b.md`.
- `02-A-modelos/` — CIU em argila NA com MC, HS, HSsmall, SSC e Modified Cam-Clay: Af, Su e trajetórias.
  - `cu_modelos.py` (modelos e ensaio), `figs.py` (roda tudo e gera `resumo_cu.csv` e `figuras/`), `run.py` (teste rápido).
  - `resultados-cu-modelos-constitutivos.md` — resumo dos resultados.
- `ROADMAP.md` — próximos passos.

## Rodar
```
cd 02-A-modelos
python figs.py
```
Requer numpy, scipy e matplotlib.
