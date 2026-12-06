import sys, time, json
sys.path.insert(0, '.')
from cu_modelos import *
print("alpha, beta =", ALPHA, BETA, " M_MC =", MC_M, " M_SSC =", M_SSC)
g = strain_grid()
res = []
for p0 in (100.0,):
    for f in (run_mc, run_mcc, run_hs, lambda p, g: run_hs(p, g, small=True)):
        t=time.time(); r = f(p0, g); res.append(r); print(r["model"], round(time.time()-t,1),'s')
    res.append(run_ssc(p0))
for r in res:
    s = summarize(r); print({k:(round(v,3) if isinstance(v,float) else v) for k,v in s.items()})
print("MCC analítico:", mcc_analytic(100.0))
