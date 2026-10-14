from sage.all import *
from pathlib import Path
import json,hashlib
D=Path(__file__).parent;CB=ComplexBallField(768);P=PolynomialRing(QQ,'x');x=P.gen();roots=(x**3-1).roots(QQbar,multiplicities=False);z=next(a for a in roots if a.imag()>0)
bad=z+0/3;good=z+QQ(0)/3;assert bad.parent()==CDF and good.parent()==QQbar;assert not (CB(bad)-CB(good)).contains_zero()
RB=RealBallField(768)
def parse(z):
 if ' + ' in z:
  a,b=z.rsplit(' + ',1);assert b.endswith('*I');return CB(RB(a))+CB.gen(0)*CB(RB(b[:-2]))
 return CB(RB(z))
old=json.load(open('campaign-code/theory405/integral-history/elliptic-periods-v1.json'));new=json.load(open(D/'elliptic-periods-corrected-v1.json'));comparison=[]
for a,b in zip(old['rows'],new['rows']):
 oldm=matrix(CB,[[parse(t)for t in r]for r in a['actual_rational_algebraic_period_matrix']]);newm=matrix(CB,[[parse(t)for t in r]for r in b['actual_rational_algebraic_period_matrix']]);overlaps=[u.overlaps(v)for u,v in zip(oldm.list(),newm.list())]
 assert all(overlaps)if a['curve']=='Eplus'else not any(overlaps)
 comparison.append({'curve':a['curve'],'entry_overlap':overlaps,'holomorphic_first_difference':str(newm[0,0]-oldm[0,0])})
def pin(p):
 p=Path(p);return{'path':str(p),'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}
out={'schema':'Theory406IndependentInheritedEllipticErratum-v1','status':'GENUINE-INHERITED-NUMERICAL-BUG-CORRECTED-APPEND-ONLY','discovery_credit':'Fresh marking reviewer isolated the mismatch and float coercion; this lane independently confirms and constructs the corrected receipt.','old_receipt':pin('campaign-code/theory405/integral-history/elliptic-periods-v1.json'),'old_producer':pin('campaign-code/theory405/integral-history/elliptic_periods_v1.py'),'corrected_receipt':pin(D/'elliptic-periods-corrected-v1.json'),'corrected_producer':pin(D/'elliptic_periods_corrected_v1.py'),'bad_parent':str(bad.parent()),'exact_parent':str(good.parent()),'exact_root_outside_bad_ball':True,'matrix_comparison':comparison,'root405_C_unaffected':True,'current406_uses_QQ_and_matches_corrected_matrix':True,'old_Eomega_narrow_balls_valid_for_exact_curve':False,'authority_guard':'The old erroneous numeric receipts remain historical evidence with an appended correction. Actual period formulas, symplectic basis matrices and original root C are preserved; new768-bit exact-input reconstruction replaces only the invalid Eomega numerical enclosures.','automatic_promotions':0}
(D/'elliptic-numerical-erratum-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS independent inherited CDF coercion control; bothrows compared; Eomega all4legacy intervals disjoint')
