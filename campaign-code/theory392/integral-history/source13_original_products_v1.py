from pathlib import Path
from fractions import Fraction as Q
import json
from sage.all import PolynomialRing,ZZ,matrix
D=Path(__file__).parent;rows=[]
for n in[5,8,11]:
 A=PolynomialRing(ZZ,['x'+str(i)for i in range(n)]);xs=A.gens();M=matrix.identity(A,2)
 for x in xs:M=M*matrix(A,[[0,x**3],[-x**2,0]])
 assert M.det()==__import__('functools').reduce(lambda a,b:a*b,[x**5 for x in xs],A.one())
 W=matrix(ZZ,[[a(*([3]*n))for a in row]for row in M.rows()]);ds=W.smith_form()[0];lengths=[abs(int(ds[i,i])).bit_length()for i in range(2)]
 vals=[int(ZZ(abs(ds[i,i])).valuation(3))for i in range(2)];assert sum(vals)==5*n
 rows.append(dict(depth=n,full_rank2_transition_product=list(map(lambda r:list(map(str,r)),M.rows())),specialized_matrix=list(map(list,W.rows())),specialized_Smith=list(map(int,ds.diagonal())),vertical_length=sum(vals),separate_invariant_lengths=vals,horizontal_lengths=[5]*n,source_perfect_complex='[A² --product(T_s)--> A²]; determinant product(xi_s^5), hence acyclic afterinverting q_n and boundedfinitefree. At branchxi_s only T_s is noninvertible and hasSmith xi_s²,xi_s³; totalbranchlength5. Samefractionfieldrank2 aftercanonicalrho because determinantmaps3^(5n).'))
valuations=[]
for h in[0,1,4]:
 for parity in[0,1]:
  es=[3-((s+parity)%2)for s in range(20)];v=sum(Q(e,3**(h+s))for s,e in enumerate(es));limit=Q(33 if parity==0 else 27,8*3**h);assert v<limit
  valuations.append(dict(start=h,row_parity=parity,normalized_v_xi0=1,depth20_valuation=str(v),infinite_sum=str(limit),hostile_threshold=str(limit+1),arbitrarily_long_products_never_enter_that_valuation_ball=True))
out=dict(schema='Theory392OriginalAinfProducts-v1',source_actions=[13],actual_original_transition='T_s=[[0,xi_s³],[-xi_s²,0]] aftertransportingsemilinearity; xi_s=phi^(-s)(xi). This retainsbothsourcecoordinates and alternatingrowparity, instead of repeating an independent scalar depth.',rows=rows,topology_probe=valuations,proof='ReduceAinf modulo3 toO_C^flat. Forstandard rankone tiltvaluation normalizev(xi mod3)=1. Frobeniusinverse givesv(xi_s)=3^-s. Everyactualnonzero productentry hasalternatingexponents3,2, so itsvaluation increases to(33/8)3^-h or(27/8)3^-h, a finitepositive limit. Therefore entries fail totendtozero in the quotientvaluationtopology; consequently theycannot tendtozero inAinf topology inducingthat quotienttopology. Choose avaluationthreshold above thedisplayedlimit for an exact hostile neighborhood. Canonicalrho sends everyxi_s to3 and producesgrowing3adicvaluation; specializationdoesnotreflectthis topologicalproperty.',source_minor_application='The literal source determinantlemma applies tothedeclared finiteoriginal rank2transitionperfectcomplex: pairwisenonassociatedxi_s primes, supportq_n, fixedfractionfieldrank2, horizontalDVRlength5 each; canonicalAinf->W(k) givesvertical5n. This isreceiverlocal finiterankstatement, not thewholegeometricK_n perfectcomplex or infiniteanalyticcomparison.',omega_guard='Retain the transported divided-target Galoistwist phi(q_g)^r. Powered sourceomega_n chartsare not standardWitt reductioncoordinates. This coefficientprobe doesnot remove thattwist.',remaining='An infiniteRoos inverse cannot beconstructed by the specializedgeometricseries without an additionaltopology/moduleestimate; originaltotalK_n, completedtensor/productcomparison, Bhat[3] andBhat/3 remainpending.',automatic_promotions=0)
(D/'original-ainf-products-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True,default=int)+'\n');print([(r['depth'],r['vertical_length'],r['separate_invariant_lengths'])for r in rows])
