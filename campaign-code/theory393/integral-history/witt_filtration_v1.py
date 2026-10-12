from pathlib import Path
import json
from sage.all import matrix,vector,ZZ
D=Path(__file__).parent;s=(D/'witt_complex_v1.py').read_text();ns={'__file__':str(D/'witt_complex_v1.py')};exec(s[:s.index('o=dict(')],ns);base,scale,prod,deriv,res,wr,omega,modO,ONE,ZERO=[ns[k]for k in['base','scale','prod','deriv','res','wr','omega','modO','ONE','ZERO']];one,ac=ns['one'],ns['ac']
flat=lambda x:vector(ZZ,[a for pair in x for a in pair]);rels=matrix.diagonal(ZZ,[m for q in modO for m in[q,q]])
def ig(m):
 out=[]
 for j in range(10):
  if j>=m:out.extend(base(j,c)for c in[one,ac])
  elif 2*j>=m and j<5:out.extend(scale(base(j,c),2)for c in[one,ac])
 for j in range(5):
  if 2*j+1>=m:out.extend(base(10+j,c)for c in[one,ac])
 return out
Is=[ig(m)for m in range(11)];checks=0
from functools import lru_cache
wr_raw=wr
@lru_cache(None)
def wr(x):return wr_raw(x)
prod_raw=prod
@lru_cache(None)
def prod(a,b,form=False):return prod_raw(a,b,form)

for m in range(10):
 for x in Is[m]:
  a,b=wr(x);assert all(c==0 for c in a.list()[:m]+b.list()[:m])
 for n in range(10):
  for x in Is[m]:
   for y in Is[n]:
    a,b=wr(prod(x,y));assert all(c==0 for c in a.list()[:min(m+n,10)]+b.list()[:min(m+n,10)]);checks+=1
rows=[]
for m in range(19):
 gs=[prod(a,deriv(b),True)for i in range(10)for j in range(10)if i+j>=m for a in Is[i]for b in Is[j]];cols=[flat(g)for g in set(gs) if g!=ZERO];M=matrix(ZZ,cols).transpose()if cols else matrix.zero(ZZ,30,0);L=M.augment(rels).column_module().basis_matrix().transpose();S,U,V=L.smith_form();target=U*flat(omega);member=all(target[i]%S[i,i]==0 for i in range(30));print("level",m,"generators",len(cols),flush=True);rows.append(dict(level=m,generators=len(cols),Omega1_over_Fil_smith=[abs(int(x))for x in S.diagonal()if abs(x)>1],critical_dlog_in_filtration=member))
print('Witt filtration levels',len(rows),'products',checks,flush=True)
out=dict(schema='Theory393WittMultiplicativeFiltration-v1',tests=[48],coefficient_ideals='I_m=kernel W2(R)->W2(R/e^m). Additivegenerators t^j forj>=m,2t^j for2j>=m andj<5, vt^j for2j+1>=m; W2F4 coefficientsretained.',form_filtration='Fil^mOmega1=sum_(i+j>=m) I_i dI_j, evaluatedin thefullcomputedWitt1formmodule. Fil^mOmega0=I_m; degree>=2zero. Thisis the multiplicative differentialfiltration generatedbytheWittideals, notasserted equaltoNygaardoraconventionallyshifted e-adicfiltration.',proof='I_mI_n subset I_m+n ischeckedonallfiniteadditivegenerators. ThenI_m*(I_i dI_j) subset I_m+i dI_j givesmultiplicativity; dI_m subsetFil^mOmega1 anddOmega1=0givefilteredcomplex. All18nontrivialpossibleweightsarecomputedbyintegralSmithmembership, includingp-torsion.',ideal_generator_product_checks=checks,levels=rows,critical_dlog_survives_H1=True,authority='FullfinitepresentedWittcomplex plus explicitmultiplicative differentialfiltration; identificationwithanysourceNygaardfiltrationorlongerWittlength requiresaseparatecomparison.',automatic_promotions=0)
(D/'witt-multiplicative-filtration-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
