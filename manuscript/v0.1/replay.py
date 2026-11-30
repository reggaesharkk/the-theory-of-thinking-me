"""Supplementary independent replay for manuscript; NumPy and SymPy required."""
import itertools, json
from pathlib import Path
import numpy as np
import sympy as s
T,R,k=s.symbols('T R k')
a,b,c,d,e,f,g=map(s.Rational,['1.2','.35','1','.3','.55','.25','.45'])
A=c*(g*b+a*T*(e+f*T)); B=g*b*d-a*T*(c*(e+f*T)-d*f*T); C=-a*f*d*T*T
P=A*R**2+B*R+C
rp=-s.diff(P,T)/s.diff(P,R)
num=s.factor(s.together(1/T+c*rp/(c*R+d)-2*rp/R+1/(1-T)).as_numer_denom()[0])
stat=s.Poly(s.together(s.resultant(P,num,R)/T**3).as_numer_denom()[0],T).clear_denoms()[1].primitive()[1]
if stat.LC()<0: stat=-stat
lo,hi=s.Rational(2290853819477,10**13),s.Rational(2290853819478,10**13)
K=s.Poly(20026353532500*k**7-2341194001571880*k**6+69234730098312996*k**5-44486811092716694*k**4-105443821764848921*k**3+51179263693308400*k**2+15258984723582600*k-1027908737856000,k)
klo,khi=s.Rational(134048154236,10**11),s.Rational(134048154237,10**11)
if not stat.count_roots(0,1)==stat.count_roots(lo,hi)==K.count_roots(klo,khi)==1: raise RuntimeError('root count mismatch')
tables=np.array([tr+o for tr in itertools.product(range(3),repeat=6) for o in itertools.product(range(2),repeat=3)],dtype=np.uint8)
trans=tables[:,:6].reshape(-1,3,2); outs=tables[:,6:]; ix=np.arange(len(tables)); perm=np.array([0,2,1]); rel=np.concatenate([perm[trans[:,perm,:]].reshape(-1,6),outs[:,perm]],axis=1)
results={}
for length in (0,1,2,4):
 seqs=[q for n in range(length+1) for q in itertools.product(range(2),repeat=n)]
 obs=[]
 for q in seqs:
  state=np.zeros(len(tables),dtype=int); obs.append(outs[ix,state]);
  for act in q:
   state=trans[ix,state,act]; obs.append(outs[ix,state])
 packed=np.packbits(np.array(obs).T,axis=1); groups={}
 for i,row in enumerate(packed): groups.setdefault(row.tobytes(),[]).append(i)
 maxdiam=maxrad=maxlex=identified=0
 for group in groups.values():
  q=tables[group]; v=rel[group]; n=len(q); ecc=np.zeros(n,dtype=int)
  for start in range(0,n,128):
   p=q[start:start+128]; dist=np.minimum(np.count_nonzero(p[:,None,:]!=q[None,:,:],axis=2),np.count_nonzero(p[:,None,:]!=v[None,:,:],axis=2)); ecc[start:start+len(p)]=dist.max(axis=1)
  diam=int(ecc.max()); rad=int(ecc.min()); maxdiam=max(maxdiam,diam); maxrad=max(maxrad,rad); maxlex=max(maxlex,int(ecc[0])); identified+=diam==0
 results[str(length)]={'queries':len(seqs),'transitions':sum(map(len,seqs)),'symbols':len(obs),'classes':len(groups),'diameter_ninths':maxdiam,'consistent_minimax_ninths':maxrad,'lex_worst_ninths':maxlex,'identified_classes':int(identified)}
result={'stationary_polynomial':str(stat.as_expr()),'stationary_root_count_0_1':int(stat.count_roots(0,1)),'stationary_interval_count':int(stat.count_roots(lo,hi)),'threshold_polynomial_interval_count':int(K.count_roots(klo,khi)),'finite_family':results}
print(json.dumps(result,indent=2)); Path(__file__).with_name('replay_results.json').write_text(json.dumps(result,indent=2)+'\n')
