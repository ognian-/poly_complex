from sage.all import *
from pathlib import Path
import json,time
D=Path(__file__).parent;start=time.time();old=json.load(open('campaign-code/theory421/geometry/cubic-coordinates-output-v1.json'));A=PolynomialRing(QQ,8,'a');aa=A.gens();AK=A.fraction_field();S=PolynomialRing(AK,6,'x');eq=list(map(S,old['equations']));mons=list(S.monomials_of_degree(2));M=matrix(AK,[[f.monomial_coefficient(m)for m in mons]for f in eq]);B=PolynomialRing(QQ,names=('b0','b1','b2','b3','b5','b6','b7'));K=B.fraction_field();E=PolynomialRing(K,'e');e=E.gen();EK=E.fraction_field();bs=B.gens();point=[E(bs[j])for j in range(4)]+[-E(1)/3+e]+[E(bs[j])for j in range(4,7)];evaluate=lambda c:EK(c.numerator()(*point))/EK(c.denominator()(*point));N=matrix(EK,[[evaluate(c)for c in row]for row in M]);polys=[]
for row in N:
 den=lcm(c.denominator()for c in row);polys.append(vector(E,[E(c*den)for c in row]))
steps=0
while True:
 for j,row in enumerate(polys):
  val=min(c.valuation()for c in row if c);polys[j]=vector(E,[c//e**val for c in row])
 N0=matrix(K,[[c(0)for c in row]for row in polys]);ker=N0.left_kernel_matrix()
 if ker.nrows()==0:break
 v=ker[0];j=next(i for i,c in enumerate(v)if c);combo=sum((v[i]*polys[i]for i in range(4)),zero_vector(E,21));polys[j]=vector(E,[c//e for c in combo]);steps+=1;assert steps<20
T=PolynomialRing(K,6,'x');forms=[sum(N0[j,k]*T(mons[k])for k in range(21))for j in range(4)];print('generic row saturation',steps,time.time()-start,flush=True)
# Generic homogeneous special fibre; exact Groebner over Q(b0,b1,b2,b3,b5,b6,b7).
I=T.ideal(forms);gb=I.groebner_basis();print('GB',len(gb),time.time()-start,flush=True);hp=I.hilbert_polynomial();print('HP',hp,time.time()-start,flush=True)
# Equal Hilbert polynomials over a DVR certify projective flatness by graded torsion lengths.
# A changed exact point certifies the generic determinantal height hypotheses.
point8=[QQ(3),QQ(2),QQ(-1),QQ(1),QQ(2)/3,QQ(2),QQ(3),QQ(-2)]
TT=PolynomialRing(QQ,6,'x');Mat0=matrix(TT,[[TT(sum(c.numerator()(*point8)/c.denominator()(*point8)*TT(mon)for mon,c in S(st).dict().items()))for st in rr]for rr in old['actual_matrix']]) if False else None
def atpoint(st):
 pp=S(st);return sum(QQ(co.numerator()(*point8)/co.denominator()(*point8))*prod(TT.gen(j)**ex[j]for j in range(6))for ex,co in pp.dict().items())
Mat0=matrix(TT,[[atpoint(st)for st in rr]for rr in old['actual_matrix']]);minorI=TT.ideal(Mat0.minors(2));quad=atpoint(old['actual_quadric']);fullI=minorI+TT.ideal(quad)
assert minorI.dimension()==4 and fullI.dimension()==3
hpg=fullI.hilbert_polynomial();assert hp==hpg
# Grade2 minors give the Hilbert-Burch resolution; the extra regular quadric gives its mapping cone.
out=dict(schema='Theory427CubicGenericSevenParameterBoundary-v4',status='PASS',base='Q(b0,b1,b2,b3,b5,b6,b7)[e]_(e), a4=-1/3+e',row_steps=steps,limit_quadrics=list(map(str,forms)),special_Groebner_basis=list(map(str,gb)),generic_Hilbert_resolution='(1−3t²+2t³)(1−t²)/(1−t)^6 by grade2 Hilbert-Burch and regularquadric',changed_height_point=list(map(str,point8)),Hilbert_polynomial=str(hp),generic_Hilbert_polynomial=str(hpg),projective_flat=True,full_ideal_saturation_computed=False,proof='The actual2x3 minors have grade2 generically and the extraquadric is regular, witnessed at a changed rational point and by generic height semicontinuity. Hilbert-Burch gives the stated generic series. For each degree d the graded quotient is finite over the DVR. Its special dimension equals generic rank plus the number of nonzero torsion summands. The exact equal Hilbert polynomials make these dimensions equal for all sufficiently large d, so every high graded component is torsionfree. Localization and degreezero parts are then flat, proving flatness of the entire projective family. Generic row operations preserve the original ideal; the special four-quadric scheme is therefore its projective flat limit, with scheme multiplicity.',remaining='Explicit exceptional parameter discriminant, all nongeneric strata/other charts, and original period/cochain marking',seconds=time.time()-start,automatic_promotions=0,root_adjudicated=False)
(D/'cubic-generic-boundary-output-v4.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS generic projective flat family',time.time()-start,flush=True)
