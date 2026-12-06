"""Testes do solver contra soluções fechadas. Rodar: python -m pytest -q (ou python test_sim_b.py)."""
import numpy as np
import sim_b as s


def test_B_nuu_ida_e_volta():
    for nu in (0.15, 0.25, 0.35):
        for B in (0.5, 0.9, 0.99):
            assert abs(s.B_from_nuu(s.nuu_from_B(B, nu), nu) - B) < 1e-12


def test_padrao_plaxis_nuu_0495():
    assert abs(s.B_from_nuu(0.495, 0.25) - 0.9833) < 1e-3


def test_mc_trecho_elastico_dp_igual_1_menos_B():
    # no trecho elástico: dp' = (1 - B) * dq/3
    for B in (0.90, 0.95):
        r = s.run_mc(B)
        e1, p, q, u, ev = r.T
        i = 50
        assert abs((p[i] - s.P0) - (1 - B) * q[i] / 3) < 1e-6 * q[i]


def test_mc_qf_fechado():
    # q_f = M p'0 / (1 - M (1-B)/3)
    for B in (0.90, 1.00):
        qf = s.summarize(s.run_mc(B))["qf"]
        assert abs(qf - s.M * s.P0 / (1 - s.M * (1 - B) / 3)) < 0.2


def test_mcc_na_B1_fechado():
    Lam = (s.LAM - s.KAP) / s.LAM
    su = s.summarize(s.run_mcc(1.0, 1))["Su"]
    assert abs(su / s.P0 - s.M / 2 * 0.5**Lam) < 0.002


if __name__ == "__main__":
    for name, f in list(globals().items()):
        if name.startswith("test_"):
            f(); print("ok", name)
