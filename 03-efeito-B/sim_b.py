"""
Efeito do B de Skempton < 1 no triaxial CU (CIU), com a formulação do
Undrained A do PLAXIS: o fluido tem rigidez volumétrica Kw/n finita, obtida do B:

    Kw/n = B/(1-B) * K'          (K' = rigidez volumétrica efetiva no início do cisalhamento)
    nu_u = (3nu' + B(1-2nu')) / (3 - B(1-2nu'))      (relação usada pelo PLAXIS)
    du   = (Kw/n) * d(eps_v)

Modelos: Mohr-Coulomb (psi = 0) e Modified Cam-Clay (OCR = 1, 2, 4, 8).
Ensaio: adensamento isotrópico até p'0 = 100 kPa, cisalhamento com sigma3 constante,
controle de deformação axial até 15 %.
"""
import numpy as np, json, os

OUT = os.path.dirname(os.path.abspath(__file__))

# ---------------- parâmetros ----------------
P0 = 100.0          # p'0 (kPa) após o adensamento
NU = 0.25           # nu' (MCC e MC)
LAM, KAP, M = 0.20, 0.04, 1.00   # MCC: lambda, kappa, M (phi'cs ~ 25,4°)
N_ISO = 3.00        # volume específico na NCL isotrópica em p' = 1 kPa
E_MC = 10000.0      # MC: E' (kPa)
PHI_MC = np.degrees(np.arcsin(3 * M / (6 + M)))   # mesmo M do MCC
EPS_MAX, NSTEP = 0.15, 15000
B_LIST = [0.90, 0.92, 0.94, 0.95, 0.96, 0.97, 0.98, 0.99, 1.00]


def B_from_nuu(nu_u, nu):
    return 3 * (nu_u - nu) / ((1 + nu_u) * (1 - 2 * nu))


def nuu_from_B(B, nu):
    return (3 * nu + B * (1 - 2 * nu)) / (3 - B * (1 - 2 * nu))


def G_from_K(K, nu):
    return 3 * K * (1 - 2 * nu) / (2 * (1 + nu))


def solve_dev(D, Kw, de1, B):
    """deps_v que zera d(sigma3) total; Kw = None -> B = 1 (volume constante)."""
    a = D[0, 1] - D[1, 1] / 3.0
    if B >= 1.0:
        return 0.0
    den = D[0, 0] + Kw - D[1, 0] / 3.0 - a / 3.0
    return -a * de1 / den


def run_mcc(B, ocr, pc=None):
    """pc: p'c inicial (kPa); se None, p'c = OCR·p'0 (adensamento isotrópico)."""
    pc = ocr * P0 if pc is None else pc
    v = N_ISO - LAM * np.log(pc) + KAP * np.log(pc / P0)
    return _mcc(B, pc, v)


def v_inicial(pc):
    return N_ISO - LAM * np.log(pc) + KAP * np.log(pc / P0)


def _mcc(B, pc, v):
    p, q, u, ev = P0, 0.0, 0.0, 0.0
    K0 = v * p / KAP
    Kw = B / (1 - B) * K0 if B < 1 else None
    de1 = EPS_MAX / NSTEP
    rec = [(0.0, p, q, u, ev)]
    for i in range(NSTEP):
        K = v * p / KAP
        G = G_from_K(K, NU)
        De = np.diag([K, 3 * G])
        f = q**2 + M**2 * p * (p - pc)
        if f >= -1e-9 * pc**2:
            a = np.array([M**2 * (2 * p - pc), 2 * q])
            H = M**2 * p * pc * v / (LAM - KAP) * a[0]
            Dep = De - np.outer(De @ a, a @ De) / (a @ De @ a + H)
            # teste de carga plástica com a predição elástica
            dev_e = solve_dev(De, Kw, de1, B)
            dsig_e = De @ np.array([dev_e, de1 - dev_e / 3])
            D = Dep if a @ dsig_e > 0 else De
        else:
            D = De
        dev = solve_dev(D, Kw, de1, B)
        des = de1 - dev / 3
        dp, dq = D @ np.array([dev, des])
        if D is not De:
            dvp = dev - dp / K           # parcela plástica de eps_v
            pc += pc * v / (LAM - KAP) * dvp
        p += dp; q += dq; ev += dev
        v *= (1 - dev)
        if Kw is not None:
            u += Kw * dev
        else:
            u = (P0 + q / 3) - p      # total - efetiva
        # correção de deriva: estado volta para a superfície se for plástico
        if D is not De:
            pc = p + q**2 / (M**2 * p)
        rec.append(((i + 1) * de1, p, q, u, ev))
    return np.array(rec)


def run_mc(B):
    K = E_MC / (3 * (1 - 2 * NU)); G = E_MC / (2 * (1 + NU))
    De = np.diag([K, 3 * G])
    Kw = B / (1 - B) * K if B < 1 else None
    Mphi = M
    a = np.array([-Mphi, 1.0]); b = np.array([0.0, 1.0])   # psi = 0
    Dep = De - np.outer(De @ b, a @ De) / (a @ De @ b)
    p, q, u, ev = P0, 0.0, 0.0, 0.0
    de1 = EPS_MAX / NSTEP
    rec = [(0.0, p, q, u, ev)]
    for i in range(NSTEP):
        D = Dep if q >= Mphi * p - 1e-9 else De
        dev = solve_dev(D, Kw, de1, B)
        dp, dq = D @ np.array([dev, de1 - dev / 3])
        p += dp; q += dq; ev += dev
        u = (P0 + q / 3) - p
        rec.append(((i + 1) * de1, p, q, u, ev))
    return np.array(rec)


def summarize(r):
    e1, p, q, u, ev = r.T
    i = int(np.argmax(q))
    return dict(Su=q[i] / 2, qf=q[i], du_f=u[i], Af_aparente=u[i] / q[i],
                eps_f=e1[i] * 100, epsv_f=ev[i] * 100, pf=p[i],
                du_max=float(u.max()), du_15=float(u[-1]))


if __name__ == "__main__":
    cases = {"MC (ψ = 0)": run_mc}
    for o in (1, 2, 4, 8):
        cases[f"MCC OCR = {o}"] = (lambda B, o=o: run_mcc(B, o))
    res, curves = {}, {}
    for name, fn in cases.items():
        res[name], curves[name] = {}, {}
        for B in B_LIST:
            r = fn(B)
            curves[name][B] = r
            res[name][B] = summarize(r)
    np.save(os.path.join(OUT, "curves.npy"), curves, allow_pickle=True)
    with open(os.path.join(OUT, "resumo.json"), "w") as fh:
        json.dump({k: {str(b): v for b, v in d.items()} for k, d in res.items()}, fh, indent=1)
    print(f"phi' MC = {PHI_MC:.1f}°")
    for nu in (0.20, 0.25, 0.30):
        print(f"nu'={nu}: B com nu_u=0,495 (padrão PLAXIS) = {B_from_nuu(0.495, nu):.3f}; "
              f"nu_u=0,499 -> {B_from_nuu(0.499, nu):.4f}")
    for name, d in res.items():
        ref = d[1.0]
        print(f"\n{name}:  Su(B=1) = {ref['Su']:.1f} kPa, du_f(B=1) = {ref['du_f']:.1f} kPa, Af = {ref['Af_aparente']:.2f}")
        print("   B    Su    Su/Su1   du_f  du/du1  Af_ap  eps_v,f(%)  nu_u")
        for B in B_LIST:
            s = d[B]
            print(f"  {B:.2f} {s['Su']:6.1f} {s['Su']/ref['Su']:6.3f} {s['du_f']:6.1f} "
                  f"{s['du_f']/ref['du_f'] if abs(ref['du_f'])>1e-6 else float('nan'):6.3f} "
                  f"{s['Af_aparente']:6.3f} {s['epsv_f']:7.2f}   {nuu_from_B(B, NU):.4f}")
