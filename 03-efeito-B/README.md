# 03-efeito-B — Efeito do B de Skempton < 1 no triaxial CU

Parte da série "Parâmetros de Skempton" (dados-sim-skempton).

## Arquivos
- `sim_b.py` — solver (MC e Modified Cam-Clay) com a formulação do Undrained A do PLAXIS; roda o lote e grava `resumo.json` e `curves.npy`.
- `figuras.py` — gera as figuras 1 a 3 (rodar depois do `sim_b.py`).
- `test_sim_b.py` — testes contra soluções fechadas.
- `resultados.md` — números e leitura da primeira rodada.
- `ROADMAP.md` — próximos passos até o artigo.
- `plaxis/roteiro_soiltest.md` — como reproduzir no PLAXIS SoilTest.

## Como rodar
```
pip install -r requirements.txt
python sim_b.py
python figuras.py
python test_sim_b.py
```
O `curves.npy` (~27 MB) não vai junto: é recriado pelo `sim_b.py`.
