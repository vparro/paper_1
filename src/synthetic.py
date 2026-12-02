"""Synthetic monthly series with KNOWN rates, in the same format as the registry tables, so that the code
and the notebooks run without real data.

Writes, for one cancer, <out>/<cancer>_ec1.xlsx ... _ec4.xlsx (columns: entradas, acumulados, obitos,
censurados, remissao; one row per month from Jan/2000) and <out_km>/<cancer>.json (Kaplan-Meier S and
Greenwood-type sd for tau = 0..60, under 'fim' and under each validation cut).

    python synthetic.py --cancer colo --out dados_sint --out_km dados_km_sint --seed 1
    DADOS=dados_sint KM_DIR=dados_km_sint CUSTO=P1b LAMBDA_KM=0.1 N_MESES=264 KEST=264 \
        python rodar.py ajuste --cancer colo --dados dados_sint --partidas 4

The true rates (theta) are written to <out>/<cancer>_theta_true.json; the fit should recover them up to
the identifiability limits discussed in the paper (progression p1-p3 and r1 are weakly identified)."""
import argparse, json, os, sys
import numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import coorte as K

# Illustrative rates (per month), order K.NM = p1 p2 p3 mu1 mu2 mu3 mu4 r1 r2 r3 r4 muQ muR. Not estimates.
THETA_DEFAULT = [0.02, 0.03, 0.04, 0.004, 0.008, 0.015, 0.06, 0.05, 0.04, 0.03, 0.01, 0.002, 0.002]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--cancer', default='colo', choices=list(K.CANCERES))
    ap.add_argument('--theta', default=None, help='JSON list with the 13 rates (default: illustrative values)')
    ap.add_argument('--entries', default='60,80,70,50', help='mean monthly entries per stage EC1..EC4 (Poisson)')
    ap.add_argument('--loss', type=float, default=0.003, help='monthly fraction of the living lost to follow-up (censored)')
    ap.add_argument('--out', default='dados_sint'); ap.add_argument('--out_km', default='dados_km_sint')
    ap.add_argument('--seed', type=int, default=1)
    a = ap.parse_args(); rng = np.random.default_rng(a.seed)
    th = np.array(json.loads(a.theta) if a.theta else THETA_DEFAULT, float); assert th.size == 13
    lam = [float(x) for x in a.entries.split(',')]; N = K.N
    os.makedirs(a.out, exist_ok=True); os.makedirs(a.out_km, exist_ok=True)

    class DD: pass
    dd = DD(); dd.censura = 'entrada'; dd.remissao = 'Q'; dd.D = 126 if a.cancer in ('mama', 'prost') else 66
    dd.U = np.vstack([rng.poisson(l, N).astype(float) for l in lam]); dd.C = np.zeros((4, N))
    m = K.simula(th, dd)                                    # expected stocks without censoring
    for i in range(4):                                     # censoring: a fixed fraction of the expected living
        dd.C[i] = a.loss * np.r_[0.0, (m[i+1]['A'] + m[i+1]['R'])[:-1]]
    m = K.simula(th, dd)
    for i in range(1, 5):
        O = rng.poisson(np.maximum(m[i]['O'], 0)).astype(float)
        noise = lambda x: np.maximum(np.round(x + np.cumsum(rng.normal(0, 1, N) * np.sqrt(np.maximum(np.abs(np.diff(np.r_[0, x])), 1.0)))), 0)
        A, Rr = noise(m[i]['A']), noise(m[i]['R'])
        pd.DataFrame(dict(entradas=dd.U[i-1], acumulados=A + Rr, obitos=O, censurados=np.round(dd.C[i-1]), remissao=Rr)) \
          .to_excel(os.path.join(a.out, f'{a.cancer}_ec{i}.xlsx'))
    km = {}
    for i in range(4):                                      # KM of the true model with a binomial (Greenwood-type) sd
        S = K.impulso(th, i, 61)[0]; n = max(dd.U[i].sum(), 1.0)
        km[str(i+1)] = dict(S=S.tolist(), sd=np.sqrt(np.maximum(S * (1 - S), 0) / n).tolist(), n=int(n))
    json.dump({k: km for k in ['fim'] + [str(c) for c in range(24, N + 1, 12)]}, open(os.path.join(a.out_km, f'{a.cancer}.json'), 'w'))
    json.dump(dict(cancer=a.cancer, names=K.NM, theta=th.tolist(), seed=a.seed), open(os.path.join(a.out, f'{a.cancer}_theta_true.json'), 'w'), indent=1)
    print('written', a.out, a.out_km, 'S(60) true:', [round(100 * K.impulso(th, i, 61)[0][60], 1) for i in range(4)])

if __name__ == '__main__': main()
