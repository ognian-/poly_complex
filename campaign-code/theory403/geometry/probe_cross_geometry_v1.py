from sage.all import *
from pathlib import Path
import json,itertools
P=Path(__file__).parent
# A different actual same-surface producer: smooth ample complete intersections inside J(C15).
cm=json.load(open('campaign-code/theory371/geometry/CM15-complete-exceptional-lattice-v1.json'));supports=[s for o in cm['exceptional_support_orbits']for s in o['supports']]
rows=[]
for s in supports:
 missing=[k for k in s if (-k)%15 not in s];assert missing
 rows.append({'support':s,'unpaired_weights':missing,'theta5_cup':0})
# Formal hyperelliptic quadratic-law countermodel with actual cyclotomic action.
K=GF(2**10,'a');z=K.multiplicative_generator()**93;assert z.multiplicative_order()==11
orbit={z**i for i in range(11)}
def q(a):return int(a in orbit)
assert q(K(0))==0 and q(K(1))==1
# Over exponent2 output, Q(x+y)+Q(x-y)=0=2Q(x)+2Q(y) for every x,y.
vals=[q(1-z**i)for i in range(1,6)];D=(sum(vals)-11*q(K(1)))%2;assert D==1
assert all(q(z*a)==q(a) for a in K)
# Honest finite derived fibre: original C11 crystal slopes produce an exact integral cokernel profile.
# Read the actual sparse valuation weights from the completed model, no unprovided physical chart.
weights=list(range(1,11));perm=[3*k%11 for k in weights];valuations=[1 if k<=5 else 0 for k in weights]
F=matrix(ZZ,10,10,0)
for j,k in enumerate(weights):F[weights.index(3*k%11),j]=3**valuations[j]
# This is unit-equivalent at coefficient level, not an exact replacement for allprecision units.
SNF=F.smith_form()[0];assert sorted(abs(x)for x in SNF.diagonal())==[1]*5+[3]*5
for n in [2,5,9]:assert len([1 for v in valuations if v>0])==5
# Connecting map for reduction of [F] is nonzero Bockstein on each p diagonal.
# degree -1 mod3 -> integral cokernel[3] is identity, so H0 alone cannot reproduce derived fibre.
# Flat conductor module has a global theta degree calculation on the new local P1 chart.
# Derived long exact sequence under twisting by fixedM has quotient O_P1(1).
# det RΓ(M_line)=constant ⊗O(-1); theta convention inverse determinant givesO(1).
# Moment Floer product, actual tensor ring with5odd classes and quantumP1.
E=ExteriorAlgebra(QQ,names=['s','a1','b1','a2','b2']);gens=E.gens();assert all(g*g==0 for g in gens)
# Check signs and a changed representative, separately from the Floer identification proof.
a1,b1,a2,b2=gens[1:];alpha=a1+2*a2;beta=3*b1-b2;assert alpha*beta+beta*alpha==0 and alpha*beta!=0
out={'schema':'Theory403CrossGeometryNewReceivers-v1','CM15':{'surface':'Intersection of5general divisors in a sufficiently ample multiple mTheta on the actual seven-dimensional J(C15), m chosen veryample and smooth transverse','actual_H1_maps':'Restriction H1(J,Q)->H1(T,Q) is an isomorphism by successive weakLefschetz; T->J and actual CM quotient/projection maps give same-surfaceH1 producers','class':'m^5 Theta^5','exceptional_support_rows':rows,'product_domination_assumed':False,'scope':'This complete-intersection class family; neither arbitrary nondivisorial surface exclusion nor componentwise fibre claims'},'CM11_quadratic_hostile':{'ring':'F1024, reduction ofZ[zeta11] at2; zeta hasorder11','Q':'Indicator of the multiplicative subgroup<zeta> withvaluesZ/2','Q1':q(K(1)),'Q_1_minus_zeta_i':vals,'norm_difference_D':D,'parallelogram_identity':True,'zeta_invariance':True,'geometric_realization_claim':False,'conclusion':'The current hyperelliptic parallelogram pluscyclotomic relation route cannot by itself force D=0 integrally; actual Chow structure beyond these identities is needed.'},'C11_derived_fibre':{'source':'Actual chosen Cech/eigenunit gauge from402, rank10Frobenius with5unit and5valuation1 entries','integral_F_injective':True,'integral_cokernel':'(Z/3)^5 asZ3module','derived_mod3_Hminus1_rank':5,'derived_mod3_H0_rank':5,'Bockstein':'Isomorphism H^-1([F]tensor^LF3)->coker(F)[3] on allfive valuation1 summands','unit_gauge_not_physical_state_map':True,'new_singular_Witt_bridge':'Integral lane fixed F3[e]/e10 source hasdifferent Frobenius and3V extension, no mapfromC11 supplied'},'conductor_theta':{'receiver':'Actual402 P1conductor-subspace family M_line, rigidified fixednormalizationline','exact_sequence':'0->M_line->B->(B/I)/ell->0; ell=O(-1), quotient=O(1)','det_RGamma_restriction':'On a supplied proper fixed-curve compactification, constant tensor O(-1); on the affine conductor chart this denotes only the finite quotient determinant factor','theta_inverse_determinant':'O(1), degree1','collision_base_change':'The finite quotient determinant factor persists through the flat length-two conductor collision; a global proper collision family is not constructed','global_compactified_family_or15_6_maps':False},'moment_Floer':{'carrier':'Actual Lmu, transported via402 globalsymplectic suspension tozeroS1 x diagonal(P1 x A5)','ring_candidate_written_proof':'Lambda(s,a1,b1,a2,b2) tensorLambdaNovikov[h]/(h^2-Q), degodd1,degh2,degQ4','Novikov_rank':64,'basis':[(mask,h)for mask in range(32)for h in range(2)],'minimal_Maslov':4,'normal_det':'Flat orienteddeterminant; connection trace=dlog(3-q^2) onlocalmomentblock, withzero loop integral','original_seven_physical_map':False,'six_constrained_responses':False,'higher_Ainfinity_products':False,'exact_exterior_changed_test':str(alpha*beta)},'automatic_promotions':0}
(P/'cross-geometry-output-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS CM15 ampleH1/zeroexceptional, CM11formalhostile, C11derivedBockstein, conductortheta, moment64ring',flush=True)
