"""Copia as figuras geradas pelos scripts para figuras/ com a numeração do artigo."""
import os, shutil

AQUI = os.path.dirname(os.path.abspath(__file__))
MAPA = [
    ('02-A-modelos/figuras/cu_5modelos.png', 'FigA1_cu_5modelos_python.png'),
    ('03-plaxis-soiltest/soiltest_saida/campanha_20261204_234407/analise_skempton/figuras/01_soiltest_x_python.png', 'FigA2_soiltest_x_python.png'),
    ('03-plaxis-soiltest/soiltest_saida/campanha_20261204_234407/analise_skempton/figuras/02_trajetorias_iso.png', 'FigA3_trajetorias_CIU.png'),
    ('03-plaxis-soiltest/soiltest_saida/campanha_20261204_234407/analise_skempton/figuras/02_trajetorias_K0.png', 'FigA4_trajetorias_CK0U.png'),
    ('03-plaxis-soiltest/soiltest_saida/campanha_20261204_234407/analise_skempton/figuras/03_Af_Su_x_OCR.png', 'FigA5_Af_su_x_OCR.png'),
    ('02-A-modelos/figuras/cu_ssc_velocidade.png', 'FigA6_ssc_velocidade.png'),
    ('03-efeito-B/fig1_Su_du_x_B.png', 'FigB1_su_du_x_B.png'),
    ('03-efeito-B/fig2_trajetorias_MIT_Cambridge.png', 'FigB2_trajetorias_MIT_Cambridge.png'),
    ('03-efeito-B/fig3_du_x_eps1.png', 'FigB3_du_x_eps1.png'),
    ('03-efeito-B/fig4_plaxis_x_python_v2.png', 'FigB4_plaxis_x_python.png'),
    ('03-efeito-B/fig5_efeito_B_plaxis.png', 'FigB5_efeito_B_plaxis.png'),
]

for src, nome in MAPA:
    s = os.path.join(AQUI, *src.split('/'))
    if os.path.exists(s):
        shutil.copy2(s, os.path.join(AQUI, 'figuras', nome))
        print('ok ', nome)
    else:
        print('falta', src)
