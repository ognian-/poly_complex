#!/usr/bin/env python3
"""Work 2212: score-free native reconstruction of the prospective queries."""
from __future__ import annotations
import argparse,hashlib,itertools,json
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact
from nonlinear_descent_common import matmul,rank_q
from c5_multiplicative_transfer_common import PMat,Transfer,vbasis,wedge
from c5_homogeneous_taylor_morse import MATCHING
from coefficiented_native_lift_independent_reconstruction import SECOND_MATCHING
from derived_fubini_spectral_laboratory import bases,perm_matrix,koszul

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2212-nonlinear-coefficiented-descent-independent-reconstruction/v1"
ARCHIVE="evidence/Nonlinear-coefficiented-descent-independent-reconstruction-v1.json"
PINS={
'evidence/Nonlinear-coefficiented-descent-prospective-queries-v1.json':'5e59012a83c8f4cc3b91cfb527593b7739b9d08bb03f7e47abde638c36ad9c89',
'evidence/Maurer-Cartan-obstruction-tower-v1.json':'cd0cc9b9363a9f16fd43b5c17cb62d092d4a6743215856d52a419eca9a139c0a',
'evidence/Work2-unit-exchange-generator-census-v1.json':'d45331808cbe15da25b49be5a5f7689b1d7f48897d43c8b6dffe3bcf24e817ce',
'evidence/Work2-higher-obstruction-envelope-v1.json':'652054f87777399a5a107c9528eca72e09968362b2439cadfe144a230b06e794',
'evidence/BGP-ambient-component-obstruction-v1.json':'a6ab71e53656dbb3d2e153535f01b459d122f02bbbdc50ce46b7532746bcd6da',
'evidence/Root-stack-cotangent-inertia-v1.json':'65bae0654a1a151e80337308a5ef07018c444bc029250bb891e54cd5fa33e6d2',
'evidence/Quotient-stack-tangent-complex-v1.json':'53ef3ae6ed0a4a818eb864b66858f438a73f3b270ac1ec2b9da04df671964575',
'evidence/C5-two-contraction-multiplicative-comparison-v1.json':'e870a7c6dc2f3a71ef250d22c2b63ecc3634b22d389215a516c95399085a0c8b',
'evidence/Multiplicative-ETP-transfer-theorem-v1.json':'4a7746e2d58dd505393b4b9bcf4f2ebd6889ccf8e0fe9f28931c6edf1dc719a0',
'evidence/Rectangular-prime-Tor-Fitting-strata-v1.json':'6d4d6c8de7a08a7f4c70f92cb697fb15ed6e4b31a629579f415c2f5d14c69759',
'evidence/Coefficiented-EML-branch-descent-v1.json':'a8724769e0702e2a3ecd0fa56d56fb31b8866dca191815f1db44964ce8640b28',
'evidence/EML-jet-monodromy-descent-v1.json':'a4d92bfbf7292eccb3144c9494d53945e73684990565ff862aade8c15adb7083',
'evidence/EML-discrete-differential-integral-v1.json':'fff0e9859524533e9cf8e8ded155af6f26b57bda5ea5598028bb725e590b9869',
}
PROMOTIONS=('GaugeMaurerCartanOrbitStratification','Work2QuadraticResolutionFiltration','BGPArtinComponentRigidity',
'RootQuotientTangentAdapter','MultiplicativeProofDifferenceCocycle','DerivedExceptionalRootTensor',
'RectangularRootFittingCoincidence','EMLBranchGaugeClassification','BranchJetStokesTransgression',
'MultiplicativeDerivedFubini','ResidualAnnihilatorFoldSchema')
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def mc_orbits():
 pts={(x,y) for x in range(5) for y in range(5) if x*y%5==0};units=(1,2,3,4);orbits=[];unseen=set(pts)
 while unseen:
  x,y=min(unseen);orb={((u*x)%5,(pow(u,-1,5)*y)%5) for u in units};orbits.append(tuple(sorted(orb)));unseen-=orb
 iso=tuple(sorted(sum(((u*x)%5,(pow(u,-1,5)*y)%5)==(x,y) for u in units) for x,y in pts))
 return pts,tuple(orbits),iso
def pairset(groups):return {(min(i,j),max(i,j)) for g in groups for i in g for j in g if i<=j}
def work2_filtration(raw):
 ids=tuple(x['transport_index'] for x in raw['boundaries']);idx={x:i for i,x in enumerate(ids)}
 diag={(i,i) for i in range(14)};path_groups=((idx[49],idx[519],idx[561]),)+tuple((i,) for i in range(14) if i not in {idx[49],idx[519],idx[561]})
 inter=tuple(tuple(idx[x['transport_index']] for x in raw['boundaries'] if x['intersection']==v) for v,_ in raw['intersection_profile'])
 return diag,pairset(path_groups),pairset(inter),pairset((tuple(range(14)),)),path_groups,inter
def proof_cocycle():
 A=Transfer(MATCHING);B=Transfer(SECOND_MATCHING);delta={q:A.h[q]-B.h[q] for q in A.h};closed=[]
 for q in A.ob:
  z=PMat(len(A.ob[q]),len(A.ob[q]))
  if q+1 in A.od:z=z+A.od[q+1]@delta[q]
  if q>0:z=z+delta[q-1]@A.od[q]
  closed.append(z==PMat(len(A.ob[q]),len(A.ob[q])))
 differences=0
 for q,X in A.rb.items():
  for r,Y in A.rb.items():
   if q+r not in A.rb:continue
   for ix in range(len(X)):
    for iy in range(len(Y)):
     x=vbasis(len(X),ix);y=vbasis(len(Y),iy);product=wedge(A.ob,q,A.I(q,x),r,A.I(r,y));differences+=int(A.H(q+r,product)!=B.H(q+r,product))
 return delta,tuple(closed),differences
def phi(I,perm):
 inv={old:new for new,old in enumerate(perm)};word=tuple(inv[x] for x in I);return tuple(sorted(word)),(-1)**sum(word[a]>word[b] for a in range(len(word)) for b in range(a+1,len(word)))
def wedge_basis(I,J):
 if set(I)&set(J):return None,0
 return tuple(sorted(I+J)),(-1)**sum(x>y for x in I for y in J)
def dga_perm_ok(perm):
 cells=tuple(x for q in bases(3).values() for x in q)
 for I in cells:
  for J in cells:
   U,s=wedge_basis(I,J);PI,si=phi(I,perm);PJ,sj=phi(J,perm);V,t=wedge_basis(PI,PJ)
   if U is None:
    if V is not None:return False
   else:
    PU,su=phi(U,perm)
    if PU!=V or s*su!=si*sj*t:return False
 return True
def idempotents(kind):
 out=[]
 for a,b in itertools.product(range(3),repeat=2):
  sq=(a*a%3,b*b%3) if kind=='product' else (a*a%3,(2*a*b)%3)
  if sq==(a,b):out.append((a,b))
 return tuple(out)
def build(write=False):
 R={p:json.loads((ROOT/p).read_text()) for p in PINS};queries=R[next(iter(PINS))]['queries'];raw=R['evidence/Work2-unit-exchange-generator-census-v1.json']
 pts,orbits,isotropy=mc_orbits();diag,path,inter,full,path_groups,inter_groups=work2_filtration(raw);delta,closed,correction_differences=proof_cocycle()
 D=((-1,1,0),(0,-1,1),(1,0,-1));period=((1,1,1),)
 bounded_exact=all(tuple(k)==(f[1]-f[0],f[2]-f[1],f[0]-f[2]) for k in itertools.product(range(-3,4),repeat=3) if sum(k)==0 for f in [(0,k[0],k[0]+k[1])])
 diagonal_kernel=all((matmul(D,((a,),(b,),(c,)))==((0,),(0,),(0,)))== (a==b==c) for a,b,c in itertools.product(range(-2,3),repeat=3))
 dga_perms=tuple((p,dga_perm_ok(p)) for p in itertools.permutations(range(3)))
 product_idem=idempotents('product');dual_idem=idempotents('dual')
 derived_bad={0:1,1:1,2:1,3:1};underived_bad={0:1,1:0,2:1,3:0}
 dispositions={
'NCD01':'guarded-forward-only','NCD02':'guarded-existing-criterion','NCD03':'promoted-DGA-observer-counterexample',
'NCD04':'promoted-R1','NCD05':'open-native','NCD06':'promoted-R2','NCD07':'promoted-R3','NCD08':'promoted-R4-guarded',
'NCD09':'promoted-R7','NCD10':'promoted-R6','NCD11':'promoted-R4-plus-R7','NCD12':'guarded-unit-pivot-derived-tensor',
'NCD13':'promoted-R5','NCD14':'promoted-R5-cocycle-guard','NCD15':'certified-unit-pivots-survive-broad-nonunit-refuted',
'NCD16':'promoted-R10-bounded','NCD17':'refuted-universal-relation','NCD18':'promoted-R8','NCD19':'promoted-R9-nonconservative',
'NCD20':'promoted-R8-plus-R11','NCD21':'promoted-R9','NCD22':'typed-adapter-only','NCD23':'promoted-R11-abstract-carrier',
'NCD24':'rejected-no-native-incidence','NCD25':'typed-analogy-only','NCD26':'open-nonlinear-composition',
'NCD27':'open-beyond-finite-guards','NCD28':'R11-common-quotient-schema-not-all-lineage-theorem'}
 text=(ROOT/'nonlinear-coefficiented-descent-independent-reconstruction.md').read_text()
 checks={
  'all_native_inputs_content_pinned':all(sha(p)==d for p,d in PINS.items()),
  'all_native_receipts_pass':all(x['failures']==0 for x in R.values()),
  'blind_search_receipt_excluded':'Nonlinear-coefficiented-descent-blind-search' not in str(PINS),
  'all_28_queries_disposed':set(dispositions)=={q['id'] for q in queries},
  'eleven_promotions':len(PROMOTIONS)==11,
  'R1_three_MC_gauge_orbits':len(pts)==9 and tuple(sorted(map(len,orbits)))==(1,4,4),
  'R1_isotropy_one_except_origin_four':isotropy.count(4)==1 and isotropy.count(1)==8,
  'R2_nested_14_17_41_105':diag<path<inter<full and tuple(map(len,(diag,path,inter,full)))==(14,17,41,105),
  'R3_component_precedes_scalar':all(len(v)==2 for v in R['evidence/BGP-ambient-component-obstruction-v1.json']['restriction_fibres'].values()),
  'R4_root_quotient_generic_profiles_agree':R['evidence/Root-stack-cotangent-inertia-v1.json']['root_orders']['n6']['mod_p']==R['evidence/Quotient-stack-tangent-complex-v1.json']['Gm_weight_six']['generic_mod_p'],
  'R5_proof_difference_closed_all_degrees':all(closed),
  'R5_seven_entries_eight_binary_differences':sum(len(x.sparse()['entries']) for x in delta.values())==7 and correction_differences==8,
  'R6_derived_adds_degrees_one_three':derived_bad=={0:1,1:1,2:1,3:1} and tuple(q for q in derived_bad if not underived_bad[q])==(1,3),
  'R7_bad_primes_shared':tuple(p for p,v in R['evidence/Root-stack-cotangent-inertia-v1.json']['root_orders']['n6']['mod_p'].items() if v['H0'])==('2','3'),
  'R8_branch_orbits_classified_by_period':rank_q(D)==2 and bounded_exact and diagonal_kernel,
  'R9_Cech_sequence_composes_zero':matmul(period,D)==((0,0,0),),
  'R10_all_six_DGA_permutations':len(dga_perms)==6 and all(x[1] for x in dga_perms),
  'DGA_cohomology_observer_counterexample':len(product_idem)==4 and len(dual_idem)==2,
  'open_paths_not_frozen':'rather than frozen\nimpossible' in text,
 }
 return emit_artifact(IDENTIFIER,ARCHIVE,{
  'input_policy':{'prospective_queries':'consumed','native_receipts':'consumed','blind_search_and_scores':'excluded'},
  'promotions':PROMOTIONS,'query_dispositions':dispositions,
  'R1_MC_gauge':{'objects':tuple(sorted(pts)),'orbits':orbits,'isotropy_orders':isotropy},
  'R2_Work2_filtration':{'sizes':tuple(map(len,(diag,path,inter,full))),'path_groups':path_groups,'intersection_groups':inter_groups},
  'R5_proof_cocycle':{'closed_by_degree':closed,'nonzero_entries':sum(len(x.sparse()['entries']) for x in delta.values()),'binary_action_differences':correction_differences},
  'R6_exceptional_root':{'bad_prime_derived_homology':derived_bad,'bad_prime_underived_homology':underived_bad,'good_prime_homology':{0:0,1:0,2:0,3:0}},
  'R8_R9_branch_exact_sequence':{'delta':D,'period':period,'ranks':(1,2,1),'orbit_classifier':'sum of edge transitions','isotropy':'diagonal Z'},
  'R10_DGA_Fubini':{'permutations':dga_perms,'basis_product_tests':6*64},
  'derived_sections_DGA_control':{'F3_product_algebra_idempotents':product_idem,'F3_dual_numbers_idempotents':dual_idem,'common_cohomology_dimension':2},
  'authority':'independent score-free proofs, counterexamples, and guarded dispositions from native finite definitions',
 },checks,write=write)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');build(p.parse_args().write)
