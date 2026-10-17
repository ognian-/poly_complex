"""Actual Fermat residue expansion on the 64 literal cycle presentations.
No period truncation is promoted to an all-orders claim.
"""
from sage.all import *
from pathlib import Path
from functools import lru_cache
import json,argparse
D=Path(__file__).parent
ap=argparse.ArgumentParser();ap.add_argument('--k',default='1');ap.add_argument('--order',type=int,default=7);ap.add_argument('--output',default='octic-higher-jets-output-v1.json');a0=ap.parse_args()
k=QQ(a0.k);N=a0.order
if k==0 or N not in [3,5,7] or Path(a0.output).name!=a0.output:raise ValueError('Require nonzero rational k, order3/5/7 and local output')
R=PolynomialRing(QQ,'a');K=NumberField(R.gen()**4+2,'a');a=K.gen();Rz=PolynomialRing(K,'z');E=K.extension(Rz.gen()**2-a*a*Rz.gen()-1,'z');z=E.gen();a=E(a)
pkt=json.load(open('campaign-code/theory427/root/octic-projected-ideals-output-v1.json'));cycles=pkt['cycle_equations'];polys=[{tuple(e):E(c)for e,c in x['full_primitive_polynomial']}for x in cycles]
rows=sorted(set(e for p in polys for e in p));M=matrix(E,[[p.get(e,0)for p in polys]for e in rows])
def coords(c):
 b=list(E(c).list())+[K(0)]*2
 return sum([(list(K(q).list())+[QQ(0)]*4)[:4]for q in b[:2]],[])
def ratmat(m):return matrix(QQ,0,m.ncols()) if not m.nrows() else matrix(QQ,[[coords(m[i,j])[h]for j in range(m.ncols())]for i in range(m.nrows())for h in range(8)])
SR=PowerSeriesRing(E,'s',default_prec=N+1);s=SR.gen();kap=-(1+a*a*k)/(1-a*a*k)
rcoef={1:QQ(1),3:QQ(11)/192,5:QQ(15)/2048,7:QQ(1549)/1310720}
def r(x):return sum(c*x**i for i,c in rcoef.items()if i<=N)
t=kap*s
for n in range(3,N+1,2):t+=(kap*r(s)[n]-r(t)[n])*s**n
assert (r(t)-kap*r(s)).valuation()>N
# For central (2,2) cycles only reduction to pole3 contributes.
# At Fermat: x^b/F^ell -> (b_i-7)/(8 eps_i(ell-1))*x^(b-8ei)/F^(ell-1).
eps=[1,1,-1,1,1,-1]
@lru_cache(None)
def reducefactor(test,inc,ell):
 b=[u+v for u,v in zip(test,inc)];c=E(1)
 for i in range(6):
  while b[i]>=7:
   c*=QQ(b[i]-7)/(8*eps[i]*(ell-1));b[i]-=8;ell-=1
   if not c:return tuple(b),ell,E(0)
 return tuple(b),ell,c
constraints={n:{}for n in range(1,N+1)};bivariate={}
for pole in [1,2]:
 deg=8*pole-6
 for power in range(1,N+1):
  for j in range(power+1):
   inc=(4*j,4*j,0,4*(power-j),4*(power-j),0)
   series=(-1)**power*binomial(pole+power-1,power)*binomial(power,j)*s**j*t**(power-j)
   for pe in rows:
    target=tuple(6-e for e in pe);test=tuple((e-u)%8 for e,u in zip(target,inc))
    if max(test)>6 or sum(test)!=deg:continue
    red,ell,factor=reducefactor(test,inc,pole+power)
    if not factor:continue
    assert red==target
    if ell!=3:continue
    vals=vector(E,[p.get(pe,0)*factor for p in polys])
    key=(pole,test)
    bkey=(pole,test,j,power-j)
    bivariate[bkey]=bivariate.get(bkey,zero_vector(E,64))+(-1)**power*binomial(pole+power-1,power)*binomial(power,j)*vals
    for n in range(1,N+1):
     c=series[n]
     if c:constraints[n][key]=constraints[n].get(key,zero_vector(E,64))+c*vals
cum=matrix(QQ,0,64);reports=[];matrices={}
rel=ratmat(M).right_kernel();assert rel.dimension()==28
for n in range(1,N+1):
 d={key:val for key,val in constraints[n].items()if val};mat=matrix(E,list(d.values()))if d else matrix(E,0,64);qm=ratmat(mat);cum=cum.stack(qm);ker=cum.right_kernel();assert rel.is_subspace(ker)
 reports.append(dict(order=n,nonzero_period_rows=len(d),new_order_rank=int(qm.rank()),cumulative_rank=int(cum.rank()),coefficient_kernel_dimension=int(ker.dimension()),actual_class_kernel_dimension=int(ker.dimension()-28)))
 matrices[str(n)]=dict(rows=[dict(pole=key[0],test_monomial=list(key[1]),coefficients=list(map(str,val)))for key,val in d.items()])
 print(reports[-1],flush=True)
for tc in pkt['tangent_checks']:
 if QQ(tc['k'])==k:
  for v in [tc['v0_weights'],tc['v1_weights']]:assert cum*vector(QQ,list(map(QQ,v)))==0
# At first order this is the full prior tangent condition, not a selected character test.
assert reports[0]['actual_class_kernel_dimension']==22
bm=ratmat(matrix(E,list(bivariate.values()))); print('bivariate rank',bm.rank(),'classkernel',64-bm.rank()-28,flush=True)
# A finite grouped Pochhammer certificate for ALL two-variable Taylor coefficients.
groups={}
for pole in [1,2]:
 for ip in [0,1]:
  for jp in [0,1]:
   inc=(4*ip,4*ip,0,4*jp,4*jp,0)
   for pe in rows:
    target=tuple(6-e for e in pe);test=tuple((e-u)%8 for e,u in zip(target,inc))
    if max(test)>6 or sum(test)!=8*pole-6:continue
    rb=tuple((test[h]+inc[h])//8 for h in range(6))
    if pole+ip+jp-sum(rb)!=3:continue
    factor=prod(rising_factorial(QQ(7-pe[h])/8,rb[h])for h in range(6))
    sig=(pole,test,ip,jp,tuple(sorted(7-pe[h]+8*rb[h]for h in [0,1])),tuple(sorted(7-pe[h]+8*rb[h]for h in [3,4])))
    groups[sig]=groups.get(sig,zero_vector(E,64))+factor*vector(E,[p.get(pe,0)for p in polys])
gm=ratmat(matrix(E,list(groups.values())));assert gm.right_kernel()==bm.right_kernel()
print('all-order grouped rank',gm.rank(),'constant classes',64-gm.rank()-28,flush=True)
out=dict(all_order_constant_class_dimension=int(64-gm.rank()-28),all_order_grouped_coefficient_rows=[dict(signature=str(sig),coefficients=list(map(str,val)))for sig,val in groups.items()],bivariate_rank=int(bm.rank()),bivariate_class_kernel=int(64-bm.rank()-28),bivariate_kernel=[list(map(str,v))for v in bm.right_kernel().basis()],schema='Theory428ActualOcticHigherPeriodJets-v1',status='PASS-BOUNDED-JETS',k=str(k),order=N,t_series=str(t),branch='r(t)=kappa_k*r(s), r coefficients from proved294 exact ODE',class_dimension=36,coefficient_relations=28,reports=reports,matrices=matrices,final_kernel=[list(map(str,v))for v in cum.right_kernel().basis()],flat_classes_not_constructed_from_jets=True,formula='Expand F(s,t)^(-pole); signed Fermat exact pole reduction; pair central pole3 monomials with actual full primitive classes by socle duality.',guards=['Characteristiczero, compatible algebraic embedding, actual64 central cycle presentations and their full36 rational classspan.','Only finite jets through requestedorder; no all-orders algebraicity or new relative equations claimed.','Theory422 effective rank2 construction and Theory296 existence remain completed inputs.','No original24/Pham integral comparison.'],automatic_promotions=0,root_adjudicated=False)
(D/a0.output).write_text(json.dumps(out,indent=2)+'\n')
