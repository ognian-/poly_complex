"""Independent consumer of actual elliptic basis/C composition, ordinal83."""
from sage.all import *
from pathlib import Path
from hashlib import sha256
import json
D=Path(__file__).parent
paths=['campaign-code/theory406/integral-history/elliptic-composition-v1.json','campaign-code/theory406/integral-history/elliptic_composition_v1.py','campaign-code/theory405/integral-history/elliptic-periods-v1.json','campaign-code/theory405/root/marking/original-correspondence-period-bound-v1.json','campaign-code/theory405/root/marking/decomposition-data-v2.json','campaign-code/theory405/review-integral/period-review-receipts-v1.json','campaign-code/theory405/integral-history/elliptic_periods_v1.py']
def pin(p):
 b=Path(p).read_bytes();return dict(path=str(p),bytes=len(b),sha256=sha256(b).hexdigest())
out=json.loads(Path(paths[0]).read_text());periods=json.loads(Path(paths[2]).read_text());corr=json.loads(Path(paths[3]).read_text());data=json.loads(Path(paths[4]).read_text());reviewed=json.loads(Path(paths[5]).read_text())
CB=ComplexBallField(512);RB=RealBallField(512);ii=CB.gen(0)
def parse(s):
 if ' + 'in s:
  a,b=s.rsplit(' + ',1);assert b.endswith('*I');return CB(RB(a))+ii*CB(RB(b[:-2]))
 return CB(RB(s))
P=PolynomialRing(QQ,'x');x=P.gen();allchanges=[];checks=[]
for r,cr in zip(periods['rows'],out['factor_changes']):
 a2,a4,a6=map(QQ,r['coefficients']);roots=(x**3+a2*x*x+a4*x+a6).roots(QQbar,multiplicities=False)
 # Explicit exact order for the completed root/Legendre convention.
 e1=CB(next(q for q in roots if q.imag()==0)+a2/3)
 e2=CB(next(q for q in roots if q.imag()>0)+a2/3)
 e3=CB(next(q for q in roots if q.imag()<0)+a2/3)
 d=e1-e3;m=(e2-e3)/d;ds=d.sqrt()
 omegas=[m.elliptic_k()/ds,ii*(1-m).elliptic_k()/ds]
 etas=[ds*m.elliptic_e()-e1*omegas[0],-ii*ds*(1-m).elliptic_e()-e3*omegas[1]]
 # Eplus root negates cycles and differential, giving positive4omega.
 base=matrix(CB,[[4*q for q in omegas],[-h-a2*q/3 for h,q in zip(etas,omegas)]])
 old=base if r['curve']=='Eplus' else base*matrix(ZZ,[[1,-1],[0,1]])
 # The old producer's Eomega row contains an inherited float-coercion bug.
 # The previously independent512-bit review gives the exact marked periods.
 rev=next(q for q in reviewed['rows']if q['curve']==r['curve'])
 new=matrix(CB,[[parse(q)for q in row]for row in rev['512_bit_period_matrix']])
 legacy=matrix(CB,[[parse(q)for q in row]for row in r['actual_rational_algebraic_period_matrix']])
 legacy_compatible=all(q.contains_zero()for q in (legacy-new).list())
 assert legacy_compatible==(r['curve']=='Eplus')
 U=matrix(ZZ,cr['new_cycles_in_old_basis']);assert U.det()==1
 mat=matrix(RB,[[q.real()for q in old.row(0)],[q.imag()for q in old.row(0)]])
 assert not mat.det().contains_zero()
 isol=[]
 for j in range(2):
  vec=mat.solve_right(vector(RB,[new[0,j].real(),new[0,j].imag()]))
  for i,v in enumerate(vec):assert ceil(v.lower())==floor(v.upper())==U[i,j],(r['curve'],i,j,str(v),str(U))
  isol.append(list(map(str,vec)))
 assert all(q.contains_zero()for q in (old*U-new).list())
 expected=corr['Eplus_periods'if r['curve']=='Eplus'else'Eomega_Legendre_periods']['periods']
 expected=[parse(q)for q in expected]
 if r['curve']=='Eomega':expected[1]-=expected[0]
 assert all((old[0,j]-expected[j]).contains_zero()for j in range(2)),(r['curve'],list(map(str,old.row(0))),list(map(str,expected)))
 # Wrong transpose matters for the fixed column convention.
 assert any(not q.contains_zero()for q in (old*U.transpose()-new).list())
 allchanges.append(U);checks.append(dict(curve=r['curve'],determinant=1,integer_isolation=isol,all_four_entries_intertwine=True,old_root_holomorphic_row_matches=True,wrong_transpose_rejected=True,legacy384_producer_intervals_compatible=legacy_compatible))
S=allchanges[0].tensor_product(allchanges[1]);assert S==matrix(ZZ,out['S_tensor'])
C=matrix(ZZ,data['C']);Ct=matrix(ZZ,data['C_transpose']);Pi=matrix(QQ,data['transcendental_projector'])
Cn=matrix(ZZ,out['C_new_four_by_sixteen']);Ctn=matrix(ZZ,out['C_adjoint_new_sixteen_by_four']);G=matrix(ZZ,out['cup_matrix'])
assert S*Cn==C and Ctn==Ct*S and S.transpose()*G*S==G
assert Cn*Ctn==12*identity_matrix(ZZ,4)and Ctn*Cn==12*Pi
assert Cn.right_kernel()==C.right_kernel()
changed=vector(ZZ,[2,-3,5,1]+[0]*12);assert S*(Cn*changed)==C*changed
assert S*Cn!=S.transpose()*Cn
root=next(q for q in (x**3-1).roots(QQbar,multiplicities=False)if q.imag()>0)
bad=root+0/3;good=root+QQ(0)/3
assert parent(bad)==CDF and parent(good)==QQbar
assert not(CB(bad)-CB(good)).contains_zero()
result=dict(schema='Theory406IndependentEllipticCompositionReview-v1',automatic_promotions=0,status='PASS-CURRENT-COMPOSITION-WITH-INHERITED-RECEIPT-CORRECTION',inputs=[pin(p)for p in paths],factor_checks=checks,exact_square=True,changed_original16_input=list(map(int,changed)),wrong_S_transpose_rejected=True,
 inherited_precision_bug=dict(path=paths[6],expression='CB(z+a2/3), with Python int a2=0 for Eomega',bad_parent=str(parent(bad)),good_parent=str(parent(good)),bad_root=str(CB(bad)),exact_root=str(CB(good)),legacy384_receipt_invalid_for_exact_Eomega=True,old512_independent_review_correct=True,current406_composition_uses_QQ0=True,originalC_certificate_unaffected=True,required_action='Append-only correction/erratum for inherited405 Eomega interval receipt; keep old evidence immutable.'),
 qualification='Actual fixed rho18 elliptic bases only; completed originalC transformed by exact determinant-one Betti comparisons. No curve isogeny, equal period lattices, full134 gluing or family comparison follows.')
(D/'independent-elliptic-v1.json').write_text(json.dumps(result,indent=2)+'\n')
print('PASS elliptic basis isolation, all eight period entries, exactC square and changed input/transpose hostile',flush=True)
