"""Exact quotient observers for the independently confirmed actual family lattice."""
from sage.all import matrix, ZZ, QQ
from pathlib import Path
import json
OUT=Path('campaign-code/theory360/review/periods')
raw=json.load(open(OUT/'first-snapshot/whole-family-saturation-probe.json'))
H=matrix(ZZ,raw['whole_family_hnf']);D,U,V=H.smith_form()
assert U*H*V==D and abs(U.det())==abs(V.det())==1
debt=[]
for i in range(84):
 if D[i,i]>1:debt.append({'modulus':int(D[i,i]),'observer':[int(c)%int(D[i,i]) for c in V.column(i)]})
assert sorted(q['modulus']for q in debt)==[3,3,3,3,9]
inverse=H.change_ring(QQ).inverse()
nine=9*inverse
assert all(x.denominator()==1 for x in nine.list())
three=3*inverse
assert any(x.denominator()>1 for x in three.list())
hostiles=[]
for i in range(84):
 coefficients=inverse.row(i)
 if any(x.denominator()>1 for x in coefficients):
  ob=[j for j,q in enumerate(debt)if q['observer'][i]%q['modulus']]
  hostiles.append({'native_basis_index':i,'violated_observers':ob,'minimal_multiple':int(max(x.denominator()for x in coefficients))})
# Every HNF row satisfies all quotient observers; this is exact mod3/mod9.
for row in H.rows():
 for q in debt:assert sum(x*y for x,y in zip(row,q['observer']))%q['modulus']==0
out={'schema':'Theory360ActualFamilyIntegralQuotientObservers-v1','automatic_promotions':0,'lattice_rank':84,'index':729,'quotient_invariants':[3,3,3,3,9],'quotient_exponent':9,'all_ninefold_native_basis_classes_in_lattice':True,'threefold_basis_classes_all_in_lattice':False,'debt_observers':debt,'native_basis_classes_outside_family':hostiles,'authority':'Exact Smith quotient of independently reconstructed actual-family image lattice; membership observer only; not integral MHS or geometric target cycle claim'}
(OUT/'integral-debt-receipt.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items()if k not in ('debt_observers','native_basis_classes_outside_family')},indent=2));print('outside native basis classes:',len(hostiles))
