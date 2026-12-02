import json, glob, sys, os, numpy as np
P=os.environ.get('SRC', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))   # folder with coorte.py and dados_km/
sys.path.insert(0,P); import coorte as K
R=os.environ.get('RESULTS', 'resultados_B'); C=['colo','colo_utero','mama','prost','pulm']
KM={c:[json.load(open(f'{P}/dados_km/{c}.json'))['fim'][str(i)]['S'][60] for i in range(1,5)] for c in C}
def ler(p):
    u={}
    for f in sorted(glob.glob(p)):
        for l in open(f):
            if l.strip(): x=json.loads(l); u[(f.split('_')[-1] if 'cob' in f else '', x.get('b'),x.get('r'),x.get('cen'),x.get('W'))]=x
    return list(u.values())
S60=lambda th: [float(K.impulso(np.array(th),i,61)[0][60]) for i in range(4)]
out={}
for c in C:
    o={}
    for lam in ['0','0.1','1']:
        for suf in ['','_remS']:
            f=f'{R}/p1b_lam{lam}/ajuste_{c}_entrada{suf}.json'
            try: a=json.load(open(f))
            except FileNotFoundError: continue
            s=S60(a['theta']); o[f'aj_{lam}{suf}']=dict(S60=[100*x for x in s], dKM=[100*(x-k) for x,k in zip(s,KM[c])], custo=a['custo'], theta=a['theta'],
                 no_limite=int(sum((t<1e-6) or (t>0.299) for t in a['theta'])))
    R1=f'{R}/p1b_lam0.1'
    for suf in ['','_remS']:
        B=ler(f'{R1}/boot_{c}_entrada{suf}_[0-9]*.jsonl')
        if B: M=np.array([S60(b['theta']) for b in B]); o[f'boot{suf}']=dict(n=len(B), sd=(100*M.std(0)).tolist())
    Vs=ler(f'{R1}/vies_{c}_entrada_realista_*.jsonl')
    if Vs:
        bias=[[100*(x['est_s']['S'][i][1]-x['true_s']['S'][i][1]) for x in Vs] for i in range(4)]
        o['vies']=dict(n=len(Vs), vies=[float(np.mean(b)) for b in bias], sd=[float(np.std(b)) for b in bias], keys=sorted(Vs[0].keys()))
    Cb=ler(f'{R1}/cob_{c}_entrada_*.jsonl'); cm=[[] for _ in range(4)]; w=[[] for _ in range(4)]; cc=[[] for _ in range(4)]
    for x in Cb:
        for i in range(4):
            t=x['true_s']['S'][i][1]; m=np.array([b['est_s']['S'][i][1] for b in x['boot']]); lo,hi=np.percentile(m,[2.5,97.5])
            cm[i].append(lo<=t<=hi); w[i].append(100*(hi-lo))
            e=x['est_s']['S'][i][1] if 'est_s' in x else np.median(m); lo2,hi2=2*e-hi,2*e-lo; cc[i].append(lo2<=t<=hi2)   # basico (reflexo)
    o['cob']=dict(n=len(Cb), cob=[float(np.mean(z)) for z in cm], cob_basico=[float(np.mean(z)) for z in cc], largura=[float(np.median(z)) for z in w], tem_est='est_s' in (Cb[0] if Cb else {}))
    Vl=ler(f'{R1}/val_{c}_entrada_W*.jsonl'); r={}
    for h in ('12','36','60'):
        vv=[x for x in Vl if h in x['err']]
        if vv: r[h]=dict(O=100*float(np.median([x['err'][h]['Otot'] for x in vv])), pers=100*float(np.median([x['base'][h]['pers_tot'] for x in vv])),
                      dec=100*float(np.median([x['base'][h]['dec_tot'] for x in vv])), A=100*float(np.median([np.mean([x['err'][h][f'A{i}'] for i in range(1,5)]) for x in vv])), n=len(vv))
    o['val']=r
    out[c]=o
json.dump(out,open('analiseB7.json','w'),indent=1,default=float)
