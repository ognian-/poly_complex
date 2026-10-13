"""Euler periods and exact Levelt matrices for the four-branch CM19 candidate."""
from sage.all import *
from pathlib import Path
from itertools import product
import json
P=Path(__file__).parent;K=CyclotomicField(19);z=K.gen()
enc=lambda M:[[str(x)for x in r]for r in M.rows()]
rows=[]
for k in range(1,19):
 a=b=QQ(k)/19;c=QQ((5*k)%19)/19
 aa=b;bb=1-a;cc=2-a-c
 numer=[aa,bb];denom=[QQ(1),cc]
 diffs=[u-v for u in numer for v in denom]
 assert all(t.denominator()==19 for t in diffs)
 exponents=[1-cc,cc-aa-bb,aa-bb]
 assert all(t.denominator()==19 for t in exponents)
 # Companion matrices in Levelt's convention: infinity A, inverse-zero B.
 rootsA=[z**ZZ(19*u)for u in numer];rootsB=[z**ZZ(19*u)for u in denom]
 A=matrix(K,[[0,-prod(rootsA)],[1,sum(rootsA)]])
 B=matrix(K,[[0,-prod(rootsB)],[1,sum(rootsB)]])
 H1=A.inverse()*B
 assert (H1-1).rank()==1 and (A*B-B*A)!=0
 # No common invariant line, independently checked in eigenbases of A.
 irreducible=True
 for lam in rootsA:
  vec=(A-lam).right_kernel().basis()[0]
  irreducible &= matrix(K,[vec,B*vec]).rank()==2
 assert irreducible
 mon=[B.inverse(),H1,A]
 for M in mon:
  assert M**19==1
 rows.append(dict(k=k,euler_parameters=list(map(str,[aa,bb,cc])),
  numerator_minus_denominator=list(map(str,diffs)),local_exponent_differences=list(map(str,exponents)),
  infinity_companion=enc(A),inverse_zero_companion=enc(B),reflection=enc(H1),
  independent_common_eigenline_test=True,all_projective_local_orders=19))
phi={1,2,4,5,7,8,9,13,16};ordered=[];catalogue={}
for a0,b0,c0 in product(range(1,19),repeat=3):
 d0=(-a0-b0-c0)%19
 if not d0:continue
 quad=(a0,b0,c0,d0)
 hs=[-1+sum((-k*t)%19 for t in quad)//19 for k in range(1,19)]
 if not all(0<=hs[k-1]-int(k in phi)<=1 for k in range(1,19)):continue
 ordered.append(quad);catalogue.setdefault(tuple(sorted(quad)),hs)
assert len(ordered)==1842 and len(catalogue)==89
family_rows=[]
for quad in sorted(catalogue):
 a,b,c=[QQ(t)/19 for t in quad[:3]];aa=b;bb=1-a;cc=2-a-c
 numer=[aa,bb];denom=[QQ(1),cc]
 assert all((u-v).denominator()==19 for u in numer for v in denom)
 ra=[z**ZZ(19*u)for u in numer];rb=[z**ZZ(19*u)for u in denom]
 A=matrix(K,[[0,-prod(ra)],[1,sum(ra)]]);B=matrix(K,[[0,-prod(rb)],[1,sum(rb)]])
 H=A.inverse()*B;assert (H-1).rank()==1
 for lam in set(ra):
  V=(A-lam).right_kernel();assert V.dimension()==1
  vv=V.basis()[0];assert matrix(K,[vv,B*vv]).rank()==2
 typ=[]
 for M in [B.inverse(),H,A]:
  if M.charpoly().discriminant()==0:
   lam=M.trace()/2;U=M/lam
   assert U!=1 and (U-1)**2==0;typ.append('nontrivial-unipotent')
  else:
   power=M**19;assert power==power[0,0]*identity_matrix(K,2)
   typ.append('order19')
 family_rows.append(dict(exponents=list(quad),parameters=list(map(str,[aa,bb,cc])),
  local_projective_types=typ,irreducible=True,infinity=enc(A),inverse_zero=enc(B)))
chosen=(1,1,5,12)
hchosen=[-1+sum((-k*t)%19 for t in chosen)//19 for k in range(1,19)]
unitary_characters=[k for k in range(1,19)if hchosen[k-1]==2]
assert len(unitary_characters)>0
out={'schema':'Theory394CM19Monodromy-v1','automatic_promotions':0,
 'receiver':'Smooth family C_lambda: y^19=x(x−1)(x−lambda)^5, lambda in P1 minus{0,1,infinity}',
 'period_derivation':'After multiplying the kth eigendifferential by the appropriate integral powers, use omega=x^(-a)(1−x)^(-b)(x−lambda)^(-c)dx. The 0-to-lambda twisted cycle gives lambda^(1−a−c) B(1−a,1−c) 2F1(b,1−a;2−a−c;lambda). All fractional a,b,c lie in(0,1), so this beta integral is nonzero.',
 'eigencohomology_rank':2,'rows':rows,
 'source':'Beukers–Heckman1989, Proposition3.2, Proposition3.3 and Theorem3.5 (Levelt), pp330–332',
 'irreducibility':'Every numerator/denominator difference is nonintegral; all18 Levelt matrix pairs independently have no common eigenline.',
 'connected_monodromy_proof':'All three projective local generators have exact odd order19. A finite irreducible subgroup of PGL2 can only be dihedral or one of A4,S4,A5; the last three lack order19. In a dihedral group every odd-order element belongs to its cyclic rotation subgroup, so three such generators would commute and preserve lines, contradiction. The same argument excludes an infinite subgroup contained in a torus normalizer. A proper connected algebraic subgroup of PGL2 fixes a point or pair; irreducibility and this normalizer exclusion therefore imply connected Zariski closure PGL2.',
 'finite_base_change':'A finite-index subgroup has the same identity component of the Zariski closure. Thus every eigensystem remains irreducible after every finite base change.',
 'historical_result_not_new':'The exact(1,1,5,12) finite-base-change obstruction already exists in Theory377. Its fresh all-character matrices above are a dependency for the changed exhaustive family test and earn no independent discovery credit.',
 'historical_input':'campaign-code/theory377/geometry/cm19-finite-base-change-proof-v1.md',
 'new_exhaustive_family_test':{'ordered_signature_compatible_quadruples':1842,'unordered_signature_compatible_multisets':89,'family_rows':family_rows,'all_conjugate_embeddings':'k=1..18 are Galois conjugates of the exactk1 matrices; noninteger differences and unipotence/order19 are preserved.',
 'proof_with_collision_cases':'Every family is irreducible. If any local element is nontrivial unipotent, neither a finite group nor a torus normalizer can contain it; irreducibility forces connected Zariski closurePGL2. If none is unipotent, all three local orders are19 and the odd-order finite/dihedral argument applies. Hence every one of these89families remains irreducible after finite base change.'},
 'new_obstruction':'No signature-compatible fully ramified cyclic19 four-branch family, among all1842 ordered tuples (89 unordered multisets), has a deck-equivariant rank-one Q(zeta19) sub-local system or family Prym projector after any finite base change.',
 'new_actual_semipositivity_application':{
 'source':'Catanese–Dettweiler2016, Theorems1.1 and1.2: Hodge bundle decomposes ample plus unitary flat; a unitary flat bundle is semiample iff its monodromy is finite.',
 'actual_family':'Pull back the(1,1,5,12) cyclic19 family by the smooth Fermat19 curveU^19+V^19=W^19, lambda=(U/W)^19; normalize the fibred surface and resolve over this base. For any further semistable reduction the finite-index monodromy obstruction persists.',
 'explicit_base_genus':153,'base_map_degree':361,'local_ramification_indices':[19,19,19],
 'deck_characters_of_pure_H10_rank2':unitary_characters,
 'period_row_convention':'Character k corresponds to row19−k above, because the displayed eigendifferential containsy^-j.',
 'actual_flat_summands':'Each displayed character has Hodge numbers(2,0). Its polarized rank2 eigensystem is unitary; the degree19 local ramification kills its finite local monodromy, so it extends as a unitary flat summand on the compact base.',
 'infinite_monodromy':'The independently reconstructed exact matrices and retained historical finite-base-change proof show infinite projective monodromy for each such summand.',
 'new_conclusion':'The actual resolved family has a nef Hodge bundle with a unitary flat quotient of infinite monodromy; that quotient, and hence the Hodge bundle, is not semiample.',
 'original_elliptic_sum_fibration_identified':False,'prescribed_CM19_factor_produced':False,
 'scope':'This new actual genus18 family tests the source semipositivity mechanism beyond the previous numerical slope0 bound. It does not replace the original same-surface mixed cup problem.'},
 'special_fibres_excluded':False,'non_equivariant_projectors_excluded':False,
 'remaining':'Investigate isolated algebraic lambda and actual periods/endomorphisms, or a genuinely different donor; keep the original mixed surface/H1/cup target.'}
P.joinpath('CM19-monodromy-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS changed89 families/1842 ordered exponents: exact irreducibility, order19/unipotent controls; original family explicitly historical')
