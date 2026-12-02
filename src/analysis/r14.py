# R14: o mesmo modelo estimado como ME (so as 3 series totais: O, A, R somados nas 4 coortes) contra o MC (12 series).
import os, sys, json, time, numpy as np
from scipy.optimize import least_squares
os.environ.update(N_MESES='264', KEST='264', CUSTO='P1b', LAMBDA_KM='0.1', REMISSAO='Q')
P=os.environ.get('SRC', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); sys.path.insert(0,P); import coorte as K
DADOS=os.environ.get('DADOS','dados'); RES=os.environ.get('RESULTS','resultados_B'); OUT=os.environ.get('OUT','.')
c=sys.argv[1]; lam=float(sys.argv[2]); NP=int(sys.argv[3]) if len(sys.argv)>3 else 20
dd=K.Dados(c,DADOS); K._carrega_km(dd,'fim')
th_mc=np.array(json.load(open(os.path.join(RES,'b8_gw',f'ajuste_{c}_entrada.json')))['theta'])
inc=lambda y,s: np.diff(y,prepend=0.0) if s!='O' else y
def tot(m,s): return sum(inc(m[i][s],s) for i in range(1,5))
Yt={s:sum(inc(dd.Yobs[i][s],s) for i in range(1,5)) for s in 'OAR'}
def res_me(th,V,phi):
    m=K.simula(th,dd); r=[(tot(m,s)[1:]-Yt[s][1:])/np.sqrt(phi[s]*V[s][1:]) for s in 'OAR']
    if lam>0: r+=[np.sqrt(lam)*(K.impulso(th,i,K.H+1)[0][1:K.H+1]-dd.KMS[i])/dd.KMsd[i] for i in range(4)]
    return np.concatenate(r)
def Vtot(th):
    V=K._variancias(th,dd); return {s:sum(V[i][s] for i in range(1,5)) for s in 'OAR'}
def phi_of(th,V):
    m=K.simula(th,dd); return {s:max(float(np.mean(((tot(m,s)[1:]-Yt[s][1:])/np.sqrt(V[s][1:]))**2)),1e-3) for s in 'OAR'}
lb,ub=K.limites('entrada'); rng=np.random.default_rng(14)
S60=lambda t:[float(K.impulso(t,i,61)[0][60]) for i in range(4)]
def wape_tot(th):
    m=K.simula(th,dd); return {s:float(np.abs(sum(m[i][s] for i in range(1,5))-sum(dd.Yobs[i][s] for i in range(1,5))).sum()/sum(dd.Yobs[i][s] for i in range(1,5)).sum()) for s in 'OAR'}
def wape_coorte(th):
    m=K.simula(th,dd); return {f'{s}{i}':float(np.abs(m[i][s]-dd.Yobs[i][s]).sum()/max(dd.Yobs[i][s].sum(),1)) for i in range(1,5) for s in 'OAR'}
L=[]
for k in range(NP):
    t0=time.time(); th=th_mc.copy() if k==0 else rng.uniform(0.001,0.05,13); phi=dict(O=1.,A=1.,R=1.)
    for it in range(4):
        V=Vtot(th); r=least_squares(lambda x:res_me(x,V,phi),np.clip(th,lb+1e-6,ub-1e-3),bounds=(lb,ub),x_scale='jac',max_nfev=400); th=r.x
        phi=phi_of(th,V) if it==0 else phi
    V=Vtot(th); rr=res_me(th,V,phi)
    L.append(dict(partida=k,theta=th.tolist(),custo=0.5*float(rr@rr),S60=S60(th),seg=time.time()-t0))
    print(c,lam,k,round(L[-1]['custo'],1),[round(x,3) for x in L[-1]['S60']],round(L[-1]['seg']),flush=True)
best=min(L,key=lambda x:x['custo'])
# fase comum de comparacao: V e phi do melhor ME, custo de cada partida
out=dict(cancer=c,lam=lam,partidas=L,melhor=best,S60_MC=S60(th_mc),
         KM60=[float(dd.KMS0[i][59]) for i in range(4)],
         wape_tot_ME=wape_tot(np.array(best['theta'])),wape_tot_MC=wape_tot(th_mc),
         wape_coorte_ME=wape_coorte(np.array(best['theta'])),wape_coorte_MC=wape_coorte(th_mc))
json.dump(out,open(os.path.join(OUT,f'r14_{c}_lam{lam}.json'),'w'),indent=1)
