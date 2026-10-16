from sage.all import *
from pathlib import Path
import json,time
D=Path(__file__).parent;start=time.time();old=json.load(open('campaign-code/theory421/geometry/cubic-coordinates-output-v1.json'));A=PolynomialRing(QQ,8,'a');aa=A.gens();AK=A.fraction_field();S=PolynomialRing(AK,6,'x');eq=list(map(S,old['equations']));mons=list(S.monomials_of_degree(2));M=matrix(AK,[[f.monomial_coefficient(m)for m in mons]for f in eq]);E=PolynomialRing(QQ,'e');e=E.gen();EK=E.fraction_field();R=PolynomialRing(QQ,names=('e','x0','x1','x2','x3','x4','x5'),order='degrevlex');ee=R.gen();xx=R.gens()[1:];T=PolynomialRing(QQ,6,'x');rows=[]
for vals in [[0,0,0,0,0,0,0,0],[1,1,0,-1,0,1,0,1],[2,0,1,0,0,-1,1,0]]:
 point=list(map(E,vals));point[4]=-E(1)/3+e
 evaluate=lambda c:EK(c.numerator()(*point))/EK(c.denominator()(*point))
 N=matrix(EK,[[evaluate(c)for c in row]for row in M]);polys=[]
 for row in N:
  den=lcm([c.denominator()for c in row]);polys.append(vector(E,[E(c*den)for c in row]))
 steps=0
 while True:
  for j,row in enumerate(polys):
   val=min(c.valuation()for c in row if c);polys[j]=vector(E,[c//e**val for c in row])
  N0=matrix(QQ,[[c(0)for c in row]for row in polys]);ker=N0.left_kernel_matrix()
  if ker.nrows()==0:break
  v=ker[0];j=next(i for i,c in enumerate(v)if c);combo=sum((v[i]*polys[i]for i in range(4)),zero_vector(E,21));assert all(c(0)==0 for c in combo);polys[j]=vector(E,[c//e for c in combo]);steps+=1;assert steps<20
 forms=[sum(N0[j,k]*T(mons[k])for k in range(21))for j in range(4)]
 I=T.ideal(forms);sat=I.saturation(T.ideal(T.gens()))[0]
 hp=sat.hilbert_polynomial();rows.append(dict(parameters_except_a4=vals,boundary='a4=-1/3+e, e->0',row_lattice_saturation_steps=steps,quadratic_rank=N0.rank(),limit_quadrics=list(map(str,forms)),projective_saturated_dimension=sat.dimension()-1,Hilbert_polynomial=str(hp),saturated_generators=list(map(str,sat.gens())),guard='Flat limit of the quadratic subspace is proved; saturation of the full family and equality to the flat limit of its support are separate. The boundary equations do not by themselves invert the original parameters.'))
 print('boundary',vals,steps,sat.dimension()-1,hp,time.time()-start,flush=True)
out=dict(schema='Theory425CubicBoundaryQuadraticLimits-v1',status='PASS',rows=rows,proof='Over the DVR Q[e]_(e), normalize rows then replace a row by an exactly divisible constant-kernel combination. These invertible generic-row operations saturate the row lattice until its reduction has rank4. This gives the unique Grassmannian limit of the original4-plane. Each displayed limiting homogeneous ideal is separately irrelevant-saturated before its Hilbert polynomial is computed.',hostile='Simply evaluating cleared equations before row-lattice saturation loses rank; applying the old inverse at1+3a4=0 is rejected. A Grassmannian limit is not automatically the Hilbert-scheme flat limit.',remaining='Saturate the entire e-family ideal, compare its limiting scheme/multiplicities with these four quadrics, select additional inverse charts and actual marked deRham/cochain/period comparison.',seconds=time.time()-start,root_adjudicated=False,automatic_promotions=0)
(D/'cubic-boundary-output-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n')
