"""
CIU (triaxial adensado isotropicamente, não drenado) em argila NA, num ponto,
com cinco modelos constitutivos: MC, HS, HSsmall, SSC e Modified Cam-Clay.

Convenção: compressão positiva; p' = (s1'+2s3')/3, q = s1-s3.
Não drenado: eps_v = 0  ->  eps_q = eps_a (triaxial).
CIU: s3 total constante  ->  dp_total = dq/3;  Du = p0' + q/3 - p'.
Skempton (Ds3 = 0):  A = Du / Dq.
"""
import numpy as np
from scipy.integrate import solve_ivp

# ---------------------------------------------------------------- parâmetros
PHI = 25.0                      # graus, c' = 0, psi = 0
SPHI = np.sin(np.radians(PHI))
MC_M = 6 * SPHI / (3 - SPHI)    # inclinação da linha de ruptura MC em compressão
LAM_S = 0.10                    # lambda* (índice de compressão modificado)
KAP_S = 0.02                    # kappa*
MU_S = 0.004                    # mu* (SSC)
NU = 0.20                       # nu_ur (igual em todos, para isolar o efeito do modelo)
PREF = 100.0                    # kPa
K0NC = 1 - SPHI
# HS (m = 1, coerente com lambda*/kappa*)
EOED_REF = PREF / LAM_S                     # 1000 kPa
E50_REF = 2 * EOED_REF                      # 2000 kPa
EUR_REF = 3 * (1 - 2 * NU) * PREF / KAP_S   # 9000 kPa
RF = 0.9
M_EXP = 1.0
# HSsmall
GUR_REF = EUR_REF / (2 * (1 + NU))          # 3750 kPa
G0_REF = 12000.0                            # kPa
G07 = 2e-4                                  # gamma_0.7
# SSC
TAU = 1.0                                   # dia (tempo de referência; OCR = 1)
M_SSC = 3.0 - 2.8 * K0NC                    # aproximação do PLAXIS para M a partir de K0nc
EPS_END = 0.20


def strain_grid(n_log=3000, n_lin=3000):
    g = np.unique(np.concatenate([[0.0], np.logspace(-7, np.log10(EPS_END), n_log),
                                  np.linspace(0, EPS_END, n_lin)]))
    return g


def out(name, p0, ea, p, q):
    ea, p, q = map(np.asarray, (ea, p, q))
    du = p0 + q / 3 - p
    with np.errstate(divide="ignore", invalid="ignore"):
        A = np.where(q > 1e-9 * p0, du / q, np.nan)
    return dict(model=name, p0=p0, ea=ea, p=p, q=q, du=du, A=A)


# ---------------------------------------------------------------- integrador multissuperfície
def multisurface(p0, surfaces, elastic, hist0, grid):
    """Integrador explícito com retorno linearizado e conjunto ativo.
    surfaces: lista de funções (p,q,h) -> (f, n(2), m(2), H, dh(lambda) )
      f      : valor da função de escoamento
      n, m   : gradiente de f e direção de fluxo em (p,q)
      H      : termo de endurecimento (df/dlambda via variáveis internas)
      upd    : função (h, lam) -> h atualizado
    elastic: (p,q,h) -> (K, G)
    """
    p, q, h = p0, 0.0, dict(hist0)
    P, Q = [p], [q]
    for k in range(1, len(grid)):
        de = np.array([0.0, grid[k] - grid[k - 1]])        # (d eps_v, d eps_q)
        h["eq"] = grid[k - 1]
        K, G = elastic(p, q, h)
        D = np.array([K, 3 * G])
        info = [s(p, q, h) for s in surfaces]
        trial = [f + n @ (D * de) for (f, n, m, H, upd) in info]
        active = [i for i, t in enumerate(trial) if t > 1e-10 * p0]
        lam = np.zeros(len(surfaces))
        while active:
            Amat = np.array([[info[i][1] @ (D * info[j][2]) - (info[i][3] if i == j else 0.0)
                              for j in active] for i in active])
            rhs = np.array([info[i][1] @ (D * de) + info[i][0] for i in active])
            sol = np.linalg.solve(Amat, rhs)
            if np.all(sol >= -1e-14):
                lam[:] = 0
                lam[active] = sol
                break
            active = [a for a, s_ in zip(active, sol) if s_ > 0]
        dep = sum(lam[i] * info[i][2] for i in range(len(surfaces))) if lam.any() else np.zeros(2)
        dsig = D * (de - dep)
        for i in range(len(surfaces)):
            if lam[i] > 0:
                h = info[i][4](h, lam[i])
        p, q = p + dsig[0], q + dsig[1]
        P.append(p); Q.append(q)
    return np.array(P), np.array(Q)


# ---------------------------------------------------------------- Mohr-Coulomb
def run_mc(p0, grid):
    E = E50_REF * p0 / PREF                     # rigidez constante (não afeta Su nem A)
    K, G = E / (3 * (1 - 2 * NU)), E / (2 * (1 + NU))
    mc = lambda p, q, h: (q - MC_M * p, np.array([-MC_M, 1.0]), np.array([0.0, 1.0]), 0.0,
                          lambda h, l: h)        # psi = 0: fluxo só desviador
    P, Q = multisurface(p0, [mc], lambda p, q, h: (K, G), {}, grid)
    return out("MC", p0, grid, P, Q)


# ---------------------------------------------------------------- Modified Cam-Clay
def run_mcc(p0, grid):
    M = MC_M
    th = 1 / (LAM_S - KAP_S)

    def el(p, q, h):
        K = p / KAP_S
        return K, 3 * K * (1 - 2 * NU) / (2 * (1 + NU))

    def yf(p, q, h):
        pc = h["pc"]
        f = q**2 + M**2 * p * (p - pc)
        n = np.array([M**2 * (2 * p - pc), 2 * q])
        H = -M**2 * p * th * pc * n[0]                 # df/dpc * dpc/dlambda
        return f, n, n, H, lambda h, l, n0=n[0]: {**h, "pc": h["pc"] * np.exp(th * l * n0)}

    P, Q = multisurface(p0, [yf], el, {"pc": p0}, grid)
    return out("MCC", p0, grid, P, Q)


# ---------------------------------------------------------------- Hardening Soil (+ small)
def hs_cap_params():
    """alfa e beta do cap tais que o ensaio oedométrico NC dê K0 = K0nc e Eoed = Eoed_ref (m = 1)."""
    eta = 3 * (1 - K0NC) / (1 + 2 * K0NC)
    r = 1 - eta / 3                                    # s3/p na trajetória K0
    a_v = 3 * (1 - 2 * NU) * PREF / (EUR_REF * r)
    a_q = eta * 2 * (1 + NU) * PREF / (3 * EUR_REF * r)
    beta = PREF / EOED_REF - a_v
    alpha2 = eta * beta / (2 / 3 * (PREF / EOED_REF) - a_q)
    return np.sqrt(alpha2), beta


ALPHA, BETA = hs_cap_params()


def run_hs(p0, grid, small=False):
    def s3(p, q):
        return max(p - q / 3, 1e-6)

    def Eur(p, q):
        return EUR_REF * (s3(p, q) / PREF) ** M_EXP

    def fbar(p, q):
        S3 = s3(p, q)
        E50 = E50_REF * (S3 / PREF) ** M_EXP
        Ei = 2 * E50 / (2 - RF)
        qa = (2 * SPHI / (1 - SPHI)) * S3 / RF
        return 2 / Ei * q / (1 - q / qa) - 2 * q / Eur(p, q)

    def el(p, q, h):
        E = Eur(p, q)
        G = E / (2 * (1 + NU))
        if small:   # HSsmall: curva de degradação de Hardin-Drnevich modificada (tangente), piso em Gur
            G0 = G0_REF * (s3(p, q) / PREF) ** M_EXP
            gam = 1.5 * h["eq"]
            G = max(G0 / (1 + 0.385 * gam / G07) ** 2, G)
        K = 2 * G * (1 + NU) / (3 * (1 - 2 * NU))
        return K, G

    def shear(p, q, h):
        d = 1e-6 * p0
        f = fbar(p, q) - h["gp"]
        n = np.array([(fbar(p + d, q) - fbar(p - d, q)) / (2 * d),
                      (fbar(p, q + d) - fbar(p, q - d)) / (2 * d)])
        m = np.array([0.0, 1.0])            # psi_m = 0 (psi = 0)
        return f, n, m, -2.0, lambda h, l: {**h, "gp": h["gp"] + 2 * l}

    def cap(p, q, h):
        pp = h["pp"]
        f = q**2 / ALPHA**2 + p**2 - pp**2
        n = np.array([2 * p, 2 * q / ALPHA**2])
        dpp_dl = (PREF / BETA) * (pp / PREF) ** M_EXP * n[0]
        return f, n, n, -2 * pp * dpp_dl, lambda h, l: \
            {**h, "pp": h["pp"] * np.exp(n[0] * l / BETA)}   # m = 1: dpp/pp = dev_p/beta

    def mcf(p, q, h):
        return q - MC_M * p, np.array([-MC_M, 1.0]), np.array([0.0, 1.0]), 0.0, lambda h, l: h

    P, Q = multisurface(p0, [shear, cap, mcf], el, {"gp": 0.0, "pp": p0, "eq": 0.0}, grid)
    return out("HSsmall" if small else "HS", p0, grid, P, Q)


# ---------------------------------------------------------------- Soft Soil Creep
def run_ssc(p0, rate_per_h=1.0, grid=None):
    """Vermeer & Neher: elástico (kappa*) + fluência viscoplástica na elipse de M_SSC;
    ruptura MC com psi = 0. Velocidade de deformação axial em %/h; tempo em dias."""
    rate = rate_per_h / 100 * 24      # 1/dia
    M2 = M_SSC**2
    ex = (LAM_S - KAP_S) / MU_S

    def rhs(t, y, onfail):
        p, q, evc = y
        K = p / KAP_S
        G = 3 * K * (1 - 2 * NU) / (2 * (1 + NU))
        pp = p0 * np.exp(evc / (LAM_S - KAP_S))
        peq = p + q**2 / (M2 * p)
        evdot = MU_S / TAU * (peq / pp) ** ex
        dfp, dfq = 1 - q**2 / (M2 * p**2), 2 * q / (M2 * p)
        dp = -K * evdot
        if onfail:                        # na linha MC: q = M p, plástico perfeito com psi = 0
            return [dp, MC_M * dp, evdot]
        eqdot = evdot * dfq / dfp
        return [dp, 3 * G * (rate - eqdot), evdot]

    ev = lambda t, y, onfail: y[1] - MC_M * y[0]
    ev.terminal, ev.direction = True, 1
    tend = EPS_END / rate
    if grid is None:
        grid = strain_grid(800, 800)
    tg = grid / rate
    s1 = solve_ivp(rhs, (0, tend), [p0, 0.0, 0.0], args=(False,), method="Radau",
                   t_eval=tg, events=ev, rtol=1e-8, atol=1e-10 * p0, max_step=tend / 200)
    T, Y = s1.t, s1.y
    if s1.status == 1:
        tf = s1.t_events[0][0]; yf = s1.y_events[0][0]
        tg2 = tg[tg > tf]
        s2 = solve_ivp(rhs, (tf, tend), yf, args=(True,), method="Radau", t_eval=tg2,
                       rtol=1e-8, atol=1e-10 * p0)
        T = np.concatenate([T, [tf], s2.t]); Y = np.hstack([Y, yf[:, None], s2.y])
    return out(f"SSC {rate_per_h:g}%/h" if rate_per_h != 1.0 else "SSC", p0, T * rate, Y[0], Y[1])


# ---------------------------------------------------------------- resumo
def summarize(r):
    i = int(np.nanargmax(r["q"]))
    j = np.where(r["q"] >= MC_M * r["p"] * (1 - 1e-4))[0]
    return dict(model=r["model"], p0=r["p0"], Su=r["q"][i] / 2, Su_p0=r["q"][i] / 2 / r["p0"],
                Af=r["A"][i], pf=r["p"][i], eaf=r["ea"][i] * 100,
                ea_mc=(r["ea"][j[0]] * 100 if len(j) else np.nan),
                A_1pct=float(np.interp(0.01, r["ea"], r["A"])),
                A_01pct=float(np.interp(0.001, r["ea"], r["A"])))


def mcc_analytic(p0):
    L = (LAM_S - KAP_S) / LAM_S
    pf = p0 * 0.5**L
    qf = MC_M * pf
    return qf / 2, (p0 + qf / 3 - pf) / qf
